#!/usr/bin/env python3
"""《低水位》音频自动化管线（R1，D-063）——无人工混音：无缝循环 + 响度归一 + 真峰值限制 + 复测。

依赖：本机 ffmpeg / ffprobe（含 loudnorm / alimiter / ebur128 / acrossfade）；纯标准库，无第三方 Python 包。

用法（在仓库根运行）：
  python3 04_engine/tools/audio_pipeline.py measure <音频文件>
  python3 04_engine/tools/audio_pipeline.py process --kind bgm|amb --in <源> --out-mp3 <目标.mp3>
        [--loop-crossfade 0.6] [--min-duration 120] [--target-i -20] [--max-true-peak -3.0]
  python3 04_engine/tools/audio_pipeline.py r1
        # 一键重做 R1：NA-82 → NA-94（BGM-A）、NA-83 → NA-95（AMB-06 雨天），并写出 r1_report.json

处理流程：
  1) 源解码为 44.1 kHz 立体声 WAV；
  2) 无缝循环单位：把源尾部 d 秒与头部 d 秒等功率交叉淡化（body + crossfade(tail, head)），
     得到长度 T-d 的单位；单位首尾在采样级连续；按需用 -stream_loop 平铺到 ≥ min_duration；
  3) 两遍 loudnorm（线性模式）到目标集成响度，真峰值上限留 0.5 dB 余量；若编码后实测真峰值仍超目标，
     自动收紧上限重试（最多 3 次）；
  4) 编码 MP3（libmp3lame VBR，去除元数据）；
  5) 复测 ebur128（响度 / LRA / 真峰值）与采样级循环接缝跳变检查，输出 JSON。

本脚本只做确定性信号处理；不生成新素材，不改变已有草稿的来源（NA-82 / NA-83 仍是 AI 生成草稿）。
"""
import argparse
import array
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SR = 44100
FFMPEG = shutil.which("ffmpeg") or "ffmpeg"
FFPROBE = shutil.which("ffprobe") or "ffprobe"


def run(cmd, capture=True):
    p = subprocess.run(cmd, stdout=subprocess.PIPE if capture else None,
                       stderr=subprocess.PIPE if capture else None)
    if p.returncode != 0:
        err = (p.stderr or b"").decode("utf-8", "replace")[-1200:]
        raise RuntimeError("命令失败：%s\n%s" % (" ".join(map(str, cmd[:6])), err))
    return p


def probe(path):
    p = run([FFPROBE, "-v", "error", "-show_entries",
             "format=duration,size,bit_rate:stream=codec_name,sample_rate,channels",
             "-of", "json", str(path)])
    info = json.loads(p.stdout.decode("utf-8"))
    st = (info.get("streams") or [{}])[0]
    fm = info.get("format") or {}
    return {
        "codec": st.get("codec_name"), "sample_rate": int(st.get("sample_rate") or 0),
        "channels": int(st.get("channels") or 0),
        "duration": round(float(fm.get("duration") or 0.0), 3),
        "size": int(fm.get("size") or 0),
        "bit_rate": int(fm.get("bit_rate") or 0),
    }


_LOUD_RE = re.compile(
    r"I:\s*(-?[\d.]+)\s*LUFS.*?LRA:\s*([\d.]+)\s*LU.*?Peak:\s*(-?[\d.]+)\s*dBFS",
    re.S)


def measure_loudness(path, target=None):
    """ffmpeg ebur128 实测：集成响度 / LRA / 真峰值（dBFS）。"""
    cmd = [FFMPEG, "-hide_banner", "-nostats", "-i", str(path), "-filter_complex",
           "ebur128=peak=true", "-f", "null", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    txt = p.stderr.decode("utf-8", "replace")
    # 取 Summary 段（最后一次出现）
    idx = txt.rfind("Summary:")
    seg = txt[idx:] if idx >= 0 else txt
    m = _LOUD_RE.search(seg)
    if not m:
        raise RuntimeError("无法解析 ebur128 输出：" + seg[-400:])
    return {"integrated_lufs": float(m.group(1)), "lra": float(m.group(2)),
            "true_peak_dbfs": float(m.group(3))}


_LOUDNORM_RE = re.compile(r"\{[^{}]*\"input_i\"[^{}]*\}", re.S)


def loudnorm_pass1(path, target_i, target_tp, target_lra):
    cmd = [FFMPEG, "-hide_banner", "-nostats", "-i", str(path), "-af",
           "loudnorm=I=%s:TP=%s:LRA=%s:print_format=json" % (target_i, target_tp, target_lra),
           "-f", "null", "-"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    txt = p.stderr.decode("utf-8", "replace")
    m = _LOUDNORM_RE.search(txt)
    if not m:
        raise RuntimeError("无法解析 loudnorm 输出：" + txt[-500:])
    return json.loads(m.group(0))


def loudnorm_pass2_filter(path, target_i, target_tp, target_lra, m):
    return ("loudnorm=I=%s:TP=%s:LRA=%s:measured_I=%s:measured_TP=%s:"
            "measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true:print_format=json" % (
                target_i, target_tp, target_lra, m["input_i"], m["input_tp"],
                m["input_lra"], m["input_thresh"], m["target_offset"]))


def build_loop_unit(src, dst_wav, crossfade):
    """构造无缝循环单位：body=T[d..T-d] + crossfade(tail=O[T-d..T], head=O[0..d]) → 长度 T-d。"""
    dur = probe(src)["duration"]
    d = float(crossfade)
    if dur <= 3 * d + 0.1:
        raise RuntimeError("源时长 %.3fs 过短，无法做 %.3fs 交叉淡化" % (dur, d))
    body_start, body_end = d, dur - d
    fc = (
        "[0:a]asplit=3[a][b][c];"
        "[a]atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS[body];"
        "[b]atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS[tail];"
        "[c]atrim=start=0:end=%.6f,asetpts=PTS-STARTPTS[head];"
        "[tail][head]acrossfade=d=%.6f:c1=tri:c2=tri[x];"
        "[body][x]concat=n=2:v=0:a=1[out]" % (body_start, body_end, body_end, dur, d, d)
    )
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
         "-filter_complex", fc, "-map", "[out]", "-ar", str(SR), "-ac", "2",
         "-c:a", "pcm_s16le", str(dst_wav)])
    return dur - d


def tile_loop(src_wav, dst_wav, min_duration):
    unit = probe(src_wav)["duration"]
    n = max(1, int(math.ceil((min_duration - 1e-6) / unit)))
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
         "-stream_loop", str(n - 1), "-i", str(src_wav),
         "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dst_wav)])
    return {"unit_seconds": round(unit, 3), "copies": n,
            "duration": probe(dst_wav)["duration"]}


def check_loop_boundary(wav_path, window=2048):
    """采样级接缝检查：边界跳变 |s[0]-s[-1]| 对比全局相邻采样差 RMS；返回比值与判定。"""
    with wave.open(str(wav_path), "rb") as w:
        ch, sw, n = w.getnchannels(), w.getsampwidth(), w.getnframes()
        if sw != 2:
            raise RuntimeError("仅支持 16-bit WAV 做接缝检查")
        w.rewind()
        n_read = min(n, SR * 2 * 3)  # 读前 3 秒足够估计相邻差 RMS
        raw_head = w.readframes(n_read // ch * ch)
        w.setpos(max(0, n - window))
        raw_tail = w.readframes(window)
    head = array.array("h")
    head.frombytes(raw_head)
    tail = array.array("h")
    tail.frombytes(raw_tail)
    if sys.byteorder == "big":
        head.byteswap(); tail.byteswap()
    # 头部窗口的相邻差 RMS（排除边界）
    diffs = [head[i + ch] - head[i] for i in range(0, len(head) - ch, ch)]
    if not diffs:
        raise RuntimeError("WAV 数据为空")
    rms = math.sqrt(sum(x * x for x in diffs) / len(diffs))
    # 边界：尾帧 → 首帧（按声道）
    jump = max(abs(tail[-ch + c] - head[c]) for c in range(ch))
    ratio = jump / (rms + 1e-9)
    return {"boundary_jump": int(jump), "adjacent_diff_rms": round(rms, 2),
            "ratio": round(ratio, 2), "pass": bool(ratio <= 8.0 or jump <= 64)}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def encode_mp3(wav_in, mp3_out, qa):
    run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav_in),
         "-map_metadata", "-1", "-ar", str(SR), "-ac", "2",
         "-c:a", "libmp3lame", "-q:a", str(qa), str(mp3_out)])


def process(src, out_mp3, kind="bgm", loop_crossfade=0.6, min_duration=0.0,
            target_i=-20.0, target_lra=11.0, max_true_peak=-3.0, qa=3,
            keep_wav_to=None):
    """完整管线：源 → 无缝单位 → 平铺 → 响度 / 真峰值 → MP3 → 复测。"""
    src, out_mp3 = Path(src), Path(out_mp3)
    before = dict(probe(src), **measure_loudness(src))
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lw_audio_") as td:
        td = Path(td)
        dec = td / "decoded.wav"
        run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
             "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(dec)])
        unit = td / "unit.wav"
        unit_dur = build_loop_unit(dec, unit, loop_crossfade)
        tiled = td / "tiled.wav"
        tile_info = {"unit_seconds": round(unit_dur, 3), "copies": 1, "duration": probe(unit)["duration"]}
        if min_duration and probe(unit)["duration"] < min_duration:
            tile_info = tile_loop(unit, tiled, min_duration)
        else:
            shutil.copyfile(unit, tiled)
        loop_check = check_loop_boundary(tiled)

        # 两遍 loudnorm + 迭代收紧真峰值上限（给 MP3 编码留余量）
        tp_try = round(max_true_peak - 0.5, 2)
        attempts = []
        final_ok = False
        for _ in range(4):
            m = loudnorm_pass1(tiled, target_i, tp_try, target_lra)
            mastered = td / "mastered.wav"
            af = loudnorm_pass2_filter(tiled, target_i, tp_try, target_lra, m)
            # 第二遍输出仍为 44.1k 立体声 WAV
            run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(tiled),
                 "-af", af, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(mastered)])
            cand = td / "cand.mp3"
            encode_mp3(mastered, cand, qa)
            after = measure_loudness(cand)
            attempts.append({"tp_ceiling": tp_try, "true_peak_dbfs": after["true_peak_dbfs"],
                             "integrated_lufs": after["integrated_lufs"]})
            final_ok = (after["true_peak_dbfs"] <= max_true_peak + 0.05
                        and abs(after["integrated_lufs"] - target_i) <= 1.0)
            if final_ok:
                break
            tp_try = round(tp_try - 0.5, 2)
        shutil.copyfile(cand, out_mp3)
        if keep_wav_to:
            Path(keep_wav_to).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(mastered, keep_wav_to)
        after = dict(probe(out_mp3), **measure_loudness(out_mp3))
    return {
        "kind": kind, "input": str(src), "output": str(out_mp3),
        "before": before, "loop": dict(tile_info, crossfade=loop_crossfade, boundary_check=loop_check),
        "master": {"target_integrated_lufs": target_i, "target_lra": target_lra,
                   "max_true_peak_dbfs": max_true_peak, "attempts": attempts},
        "after": after, "pass": bool(final_ok and loop_check["pass"]),
        "sha256": sha256(out_mp3), "size": out_mp3.stat().st_size,
    }


def job_r1():
    jobs = [
        {
            "name": "NA-94 · BGM-A《堤上》L1+L2 单轨草稿（60 s 无缝 / 峰值修复）",
            "src": ROOT / "03_audio/drafts/ai-draft_bgm_dike_base.m4a",
            "out": ROOT / "04_engine/renpy/low-water/game/audio/drafts/bgm_dike_a_draft.mp3",
            "kwargs": dict(kind="bgm", loop_crossfade=0.6, min_duration=0.0,
                           target_i=-20.0, target_lra=11.0, max_true_peak=-3.0, qa=3),
        },
        {
            "name": "NA-95 · AMB-06 雨天环境草稿（≥120 s 无缝 / 峰值修复）",
            "src": ROOT / "03_audio/drafts/ai-draft_amb_rain.wav",
            "out": ROOT / "04_engine/renpy/low-water/game/audio/drafts/amb_rain_draft.mp3",
            "kwargs": dict(kind="amb", loop_crossfade=0.35, min_duration=120.0,
                           target_i=-22.5, target_lra=7.0, max_true_peak=-3.0, qa=5),
        },
    ]
    report = {"pipeline": "04_engine/tools/audio_pipeline.py", "round": "R1 (D-063)",
              "ffmpeg": run([FFMPEG, "-version"]).stdout.decode().splitlines()[0],
              "targets": {"bgm_lufs": -20.0, "amb_lufs": -22.5, "true_peak_max_dbfs": -3.0,
                          "rain_min_duration_s": 120.0},
              "items": []}
    for j in jobs:
        print("==>", j["name"])
        r = process(j["src"], j["out"], **j["kwargs"])
        r["name"] = j["name"]
        report["items"].append(r)
        a, b = r["after"], r["before"]
        print("    before: %.3fs, %.1f LUFS, TP %.1f dBFS" % (
            b["duration"], b["integrated_lufs"], b["true_peak_dbfs"]))
        print("    after : %.3fs, %.1f LUFS, TP %.1f dBFS, %d bytes" % (
            a["duration"], a["integrated_lufs"], a["true_peak_dbfs"], a["size"]))
        print("    loop  : unit %.3fs × %d = %.3fs, boundary ratio %.2f, pass=%s" % (
            r["loop"]["unit_seconds"], r["loop"]["copies"], r["loop"]["duration"],
            r["loop"]["boundary_check"]["ratio"], r["loop"]["boundary_check"]["pass"]))
        print("    pass  :", r["pass"])
    out = ROOT / "03_audio/drafts/r1_report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("report:", out.relative_to(ROOT))
    ok = all(i["pass"] for i in report["items"])
    print("R1_ALL_PASS=%s" % ok)
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="《低水位》音频自动化管线（无缝循环 / 响度 / 真峰值）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("measure")
    m.add_argument("path")
    p = sub.add_parser("process")
    p.add_argument("--kind", choices=["bgm", "amb"], default="bgm")
    p.add_argument("--in", dest="src", required=True)
    p.add_argument("--out-mp3", required=True)
    p.add_argument("--loop-crossfade", type=float, default=0.6)
    p.add_argument("--min-duration", type=float, default=0.0)
    p.add_argument("--target-i", type=float, default=-20.0)
    p.add_argument("--target-lra", type=float, default=11.0)
    p.add_argument("--max-true-peak", type=float, default=-3.0)
    p.add_argument("--qa", type=int, default=3)
    p.add_argument("--json-out")
    sub.add_parser("r1")
    a = ap.parse_args()
    if a.cmd == "measure":
        path = Path(a.path)
        print(json.dumps(dict(probe(path), **measure_loudness(path)), ensure_ascii=False, indent=2))
    elif a.cmd == "process":
        r = process(a.src, a.out_mp3, kind=a.kind, loop_crossfade=a.loop_crossfade,
                    min_duration=a.min_duration, target_i=a.target_i, target_lra=a.target_lra,
                    max_true_peak=a.max_true_peak, qa=a.qa)
        txt = json.dumps(r, ensure_ascii=False, indent=2)
        print(txt)
        if a.json_out:
            Path(a.json_out).write_text(txt + "\n", encoding="utf-8")
        sys.exit(0 if r["pass"] else 1)
    elif a.cmd == "r1":
        sys.exit(job_r1())


if __name__ == "__main__":
    main()