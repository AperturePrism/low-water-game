#!/usr/bin/env python3
"""《低水位》假选项审计 v2（叙事 QA 辅助，不自动改稿）。

规则（D-075 机制去假选项）：
  每个选项必须让后面至少 3 句台词不同，或者让某件原本能做的事做不到。
  审计会顺着每个选项的正文与分流（-> knot）往下走，收集玩家紧接着看到的
  前 CAP 句台词，再比较选项之间的差异。

判定：
  IDENTICAL  差异 0 句且不写变量 —— 纯装饰，必须改
  THIN       差异 < 3 句且不写变量 —— 读起来不同、机制上同一件事
  STATE      正文差异 < 3 句但写了变量 —— 状态型，需人工确认下游变体是否真的不同
  OK         差异 >= 3 句

用法：python3 04_engine/tools/find_fake_choices.py [ink 根目录] [--json out.json] [--all]
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

CAP = 14
OPT_RE = re.compile(r'^(\s*)([*+])\s*(.*)$')
GATHER_RE = re.compile(r'^(\s*)-\s*$')
KNOT_RE = re.compile(r'^\s*===\s*(\S+)\s*===')


def classify(line: str) -> str:
    s = line.strip()
    if not s:
        return 'blank'
    if s.startswith('//') or s.startswith('#'):
        return 'meta'
    if s.startswith('~'):
        return 'logic'
    if s.startswith('->') or KNOT_RE.match(line):
        return 'divert'
    if s.startswith('*') or s.startswith('+') or s == '-' or s.startswith('-'):
        return 'struct'
    if s.startswith('{') or s.startswith('}'):
        return 'struct'
    return 'text'


def parse_knots(lines):
    marks = [(i, KNOT_RE.match(l).group(1)) for i, l in enumerate(lines) if KNOT_RE.match(l)]
    knots = {}
    for idx, (i, name) in enumerate(marks):
        end = marks[idx + 1][0] if idx + 1 < len(marks) else len(lines)
        knots[name] = (i + 1, end)
    return knots


def option_body(lines, start, indent):
    body = []
    i = start + 1
    while i < len(lines):
        raw = lines[i]
        if raw.strip() == '':
            body.append(raw)
            i += 1
            continue
        cur = len(raw) - len(raw.lstrip(' '))
        if cur <= indent:
            break
        body.append(raw)
        i += 1
    return body, i


def walk(lines, knots, start, end, stop_knots, cap=CAP, max_lines=800):
    texts, visited, sub = [], set(), False
    i, n = start, 0
    while i < end and len(texts) < cap and n < max_lines:
        raw = lines[i]
        kind = classify(raw)
        s = raw.strip()
        n += 1
        if kind == 'text':
            texts.append(s)
        elif kind == 'divert' and s.startswith('->'):
            target = s[2:].strip()
            if target in stop_knots or target in visited or target not in knots:
                break
            visited.add(target)
            i, end = knots[target][0], knots[target][1]
            continue
        elif kind == 'struct' and (s.startswith('*') or s.startswith('+')):
            sub = True
            break
        i += 1
    return texts, sub, sorted(visited)


def analyse(path: Path):
    lines = path.read_text(encoding='utf-8').splitlines()
    knots = parse_knots(lines)
    results = []
    i = 0
    while i < len(lines):
        m = OPT_RE.match(lines[i])
        if not m:
            i += 1
            continue
        indent = len(m.group(1))
        opts = []
        j = i
        after_block = None
        while j < len(lines):
            m2 = OPT_RE.match(lines[j])
            if m2 and len(m2.group(1)) == indent:
                body, nxt = option_body(lines, j, indent)
                opts.append({'line': j + 1, 'caption': m2.group(3).strip(), 'body': body, 'body_end': nxt})
                j = nxt
                continue
            if lines[j].strip() == '' or lines[j].strip().startswith('//'):
                j += 1
                continue
            if GATHER_RE.match(lines[j]) and len(lines[j]) - len(lines[j].lstrip(' ')) == indent:
                after_block = j + 1
                j += 1
                continue
            break
        if len(opts) >= 2:
            # 所在 knot 的结束位置
            knot_end = len(lines)
            for name, (ks, ke) in knots.items():
                if ks <= i < ke:
                    knot_end = ke
            first_diverts = []
            for o in opts:
                d = [l.strip()[2:].strip() for l in o['body'] if classify(l) == 'divert' and l.strip().startswith('->')]
                first_diverts.append(d[0] if d else None)
            cnt = Counter([d for d in first_diverts if d])
            stop_knots = {k for k, v in cnt.items() if v >= 2}
            sigs = []
            for o, d in zip(opts, first_diverts):
                body_texts = [l.strip() for l in o['body'] if classify(l) == 'text']
                logic = [l.strip() for l in o['body'] if classify(l) == 'logic']
                if d and d not in stop_knots and d in knots:
                    tail, sub, visited = walk(lines, knots, knots[d][0], knots[d][1], stop_knots | {d})
                elif d and d in stop_knots:
                    tail, sub, visited = [], False, [d]
                else:
                    start = after_block if after_block is not None else o['body_end']
                    tail, sub, visited = walk(lines, knots, start, knot_end, stop_knots)
                sigs.append({'texts': body_texts + tail, 'logic': logic,
                             'divert': d, 'sub': sub, 'knots': visited})
            n = len(opts)

            def diff(a, b):
                ca, cb = Counter(a), Counter(b)
                return sum((ca - cb).values()) + sum((cb - ca).values())

            min_pair = min(diff(sigs[a]['texts'], sigs[b]['texts']) for a in range(n) for b in range(a + 1, n))
            any_logic = any(s['logic'] for s in sigs)
            if min_pair == 0 and not any_logic:
                verdict = 'IDENTICAL'
            elif min_pair < 3 and not any_logic:
                verdict = 'THIN'
            elif min_pair < 3 and any_logic:
                verdict = 'STATE'
            else:
                verdict = 'OK'
            results.append({
                'file': str(path), 'line': opts[0]['line'], 'verdict': verdict,
                'min_pair_diff': min_pair,
                'options': [{'line': o['line'], 'caption': o['caption'],
                             'text_lines': len(s['texts']), 'divert': s['divert'],
                             'sub_choice': s['sub'], 'logic': s['logic'],
                             'preview': s['texts'][:3]}
                            for o, s in zip(opts, sigs)],
            })
        i = max(j, i + 1)
    return results


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    root = Path(args[0]) if args else Path('01_narrative/ink')
    out_json = Path(sys.argv[sys.argv.index('--json') + 1]) if '--json' in sys.argv else None
    show_all = '--all' in sys.argv
    all_res = []
    for p in sorted(root.rglob('*.ink')):
        if p.name == 'globals.ink':
            continue
        all_res.extend(analyse(p))
    counts = Counter(r['verdict'] for r in all_res)
    for r in all_res:
        if r['verdict'] == 'OK' and not show_all:
            continue
        print(f"[{r['verdict']}] {r['file']}:{r['line']}  最小差异 {r['min_pair_diff']} 句")
        for o in r['options']:
            print(f"    L{o['line']}  {o['caption'][:44]}  后续 {o['text_lines']} 句"
                  + (f"  →{o['divert']}" if o['divert'] else '')
                  + ("  含后续选项" if o['sub_choice'] else '')
                  + (f"  变量 {len(o['logic'])}" if o['logic'] else ''))
    print(f"\n共 {len(all_res)} 个选项块：" + ' / '.join(f"{k} {counts.get(k,0)}" for k in ('IDENTICAL','THIN','STATE','OK')))
    if out_json:
        out_json.write_text(json.dumps(all_res, ensure_ascii=False, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
