# 《低水位》音频分层通道 + AI 生成临时音频 / 语音接入
# 依据：03_audio/audio-plan.md（3 组 × 3 层 BGM、7 条无缝环境循环、SFX 清单）与 D-069 素材扩充包
#   - BGM 正式版分 L1 基础环境层 / L2 极简旋律层 / L3 事件层，叠加播放，不做单条整曲切换。
#   - maintenance 高（>=4）时 L2 在 5 秒内缓慢 −3dB（听感上“走远了一点”），不得出现可被读出的数值提示。
#
# 当前接入的是 AI 生成 · demo 临时资产（后续打磨逐步替换；详见 00_docs/asset-manifest.md、D-055 / D-060 / D-069）：
#   - bgm_dike_a_draft.mp3：BGM-A《低水位日常》草稿（audio_pipeline R1 处理，59.4s 循环，−20.3 LUFS）。
#   - bgm_rel_b_draft.mp3：BGM-B《关系》草稿（text_to_music 生成 60s，audio_pipeline 处理，59.4s 循环）。
#     BGM-C《低水位夜》由纯标准库程序化合成（非生成式模型、非采样）双分层：bgm_night_low_l1_draft.mp3（L1 夜风 pad）
#     + bgm_night_low_l2_draft.mp3（L2 稀疏拨音）；4-06～4-08 走 bgm_l1/bgm_l2 双通道叠加，maintenance>=4 时仅 L2 缓降 3dB。
#   - amb_rain / amb_tailor / amb_alley_night / amb_dike_wind / amb_night_low_draft.mp3：5 条环境循环草稿（均经 audio_pipeline 循环/响度/真峰值处理）。
#   - sfx_sewing_draft.mp3 / sfx_buttons_draft.mp3：日常音效草稿（loudnorm 归一）。
#   - audio/voice/*.mp3：13 条角色语音草稿（text_to_audio_plus，虚构合成音色，不克隆任何真实人物；loudnorm 归一）。
#   - 草稿音频可在设置里关闭（音乐/环境/SFX 与角色语音分开开关）；全程无声也能通关。语音开启时也不替代字幕。
#   - 正式资产导入 03_audio/final/ 并登记 manifest 后，替换草稿路径并把 LW_AUDIO_AVAILABLE 置 True。

init 1 python:

    renpy.music.register_channel("bgm_l1", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l2", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l3", mixer="music", loop=False)
    renpy.music.register_channel("amb", mixer="music", loop=True)
    renpy.music.register_channel("sfx_daily", mixer="sfx", loop=False)
    renpy.music.register_channel("voice_ai", mixer="voice", loop=False)

    # 最终音频资产（03_audio/final/）尚未导入；保持 False，避免把草稿当成正式音频。
    LW_AUDIO_AVAILABLE = False
    # AI 辅助草稿占位已接入 Ren'Py（运行期可播放，可被设置关闭）。
    LW_AUDIO_DRAFT_AVAILABLE = True

    LW_AUDIO_DRAFT_FILES = {
        "bgm_dike_a": "audio/drafts/bgm_dike_a_draft.mp3",
        "bgm_rel_b": "audio/drafts/bgm_rel_b_draft.mp3",
        "bgm_night_low_l1": "audio/drafts/bgm_night_low_l1_draft.mp3",
        "bgm_night_low_l2": "audio/drafts/bgm_night_low_l2_draft.mp3",
        "amb_rain": "audio/drafts/amb_rain_draft.mp3",
        "amb_tailor": "audio/drafts/amb_tailor_draft.mp3",
        "amb_alley_night": "audio/drafts/amb_alley_night_draft.mp3",
        "amb_dike_wind": "audio/drafts/amb_dike_wind_draft.mp3",
        "amb_night_low": "audio/drafts/amb_night_low_draft.mp3",
        "sfx_sewing": "audio/drafts/sfx_sewing_draft.mp3",
        "sfx_buttons": "audio/drafts/sfx_buttons_draft.mp3",
        "sfx_rain_umbrella": "audio/drafts/sfx_rain_umbrella_draft.mp3",
    }

    # 场景 → BGM 草稿（默认 BGM-A；关系/裁缝铺/姐姐家场景用 BGM-B）
    LW_AUDIO_BGM_SCENES = {
        "a1_05": "bgm_rel_b",
        "a1_06": "bgm_rel_b",
        "a2_02": "bgm_rel_b",
        "a2_05": "bgm_rel_b",
        "a2_06": "bgm_rel_b",
        "a3_04": "bgm_rel_b",
        "a3_07": "bgm_rel_b",
        "a4_01": "bgm_rel_b",
        "a4_03": "bgm_rel_b",
        "a4_04": "bgm_rel_b",
        "a4_05": "bgm_rel_b",
        "a4_06": "bgm_night_low",
        "a4_07": "bgm_night_low",
        "a4_08": "bgm_night_low",
    }

    # 场景 → 环境草稿（每个场景至多一条；雨 > 巷夜 > 裁缝铺 > 江堤 > 夜晚）
    LW_AUDIO_AMBIENCE_SCENES = {
        "a1_01": "amb_dike_wind",
        "a1_05": "amb_tailor",
        "a1_07": "amb_dike_wind",
        "a2_01": "amb_night_low",
        "a2_02": "amb_tailor",
        "a2_03": "amb_rain",
        "a2_06": "amb_tailor",
        "a2_07": "amb_alley_night",
        "a3_01": "amb_dike_wind",
        "a3_03": "amb_rain",
        "a3_06": "amb_dike_wind",
        "a3_08": "amb_night_low",
        "a3_09": "amb_night_low",
        "a4_01": "amb_tailor",
        "a4_02": "amb_alley_night",
        "a4_04": "amb_tailor",
        "a4_06": "amb_dike_wind",
        "a4_07": "amb_night_low",
        "a4_08": "amb_dike_wind",
    }
    # 雨天环境草稿出现场景（兼容旧常量；2-03《梅雨》、3-03《四天》）
    LW_AUDIO_RAIN_SCENES = ("a2_03", "a3_03")
    # 场景内按 label 切换环境（4-05 同一场景内 A/B/C 三地分流，D-071）
    LW_AUDIO_AMBIENCE_LABELS = {
        "ink_a4_05_a_start": "amb_rain",
        "ink_a4_05_ax_start": "amb_rain",
        "ink_a4_05_b_start": "amb_alley_night",
        "ink_a4_05_bx_start": "amb_alley_night",
        "ink_a4_05_c_start": "amb_tailor",
        "ink_a4_05_cx_work": "amb_tailor",
        "ink_a4_05_cx_pass": "amb_tailor",
        # 4-07 同一场景内按结局切换环境（D-072）
        "ink_a4_07_e_a1": "amb_night_low",
        "ink_a4_07_e_a2": "amb_night_low",
        "ink_a4_07_e_b1": "amb_alley_night",
        "ink_a4_07_e_b2": "amb_night_low",
        "ink_a4_07_e_c1": "amb_tailor",
        "ink_a4_07_e_c2": "amb_tailor",
        "ink_a4_07_e0_a": "amb_night_low",
        "ink_a4_07_e0_b": "amb_alley_night",
        "ink_a4_07_e0_c": "amb_tailor",
        "ink_a4_07_e0_common": "amb_dike_wind",
    }
    # 场景内中途起雨的 label（3-01《涨水》：「傍晚五点半，天忽然黑下来，下了一阵急雨」）
    LW_AUDIO_RAIN_LABELS = ("ink_a3_01_rain_and_umbrella",)

    # 场景内音效 label 提示（短音效，叠在环境/语音之外）
    LW_AUDIO_SFX_LABELS = {
        "ink_a4_01_stay": "sfx_sewing",
        "ink_a4_04_c_take": "sfx_buttons",
        "ink_a4_05_a_caught": "sfx_rain_umbrella",
        "ink_a4_05_c_tail": "sfx_sewing",
        "ink_a4_05_cx_work": "sfx_sewing",
    }

    # 场景内语音草稿（AI 合成音色；挂在台词所在 knot 开头，该 knot 第一句即对应台词）
    LW_VOICE_CUES = {
        "ink_a2_06_c_asked_now": "audio/voice/v_lin_a206_now.mp3",
        "ink_a3_04_c_knock_2": "audio/voice/v_lin_a304_open.mp3",
        "ink_a3_04_c_knock_1": "audio/voice/v_lin_a304_open.mp3",
        "ink_a4_04_offer": "audio/voice/v_lin_a404_offer.mp3",
        "ink_a4_04_c_take": "audio/voice/v_lin_a404_take.mp3",
        "ink_a4_04_c_think": "audio/voice/v_lin_a404_think.mp3",
        "ink_a4_04_c_decline": "audio/voice/v_lin_a404_decline.mp3",
    }
    # 台词不在 knot 第一句时，按台词原文触发语音（4-02 许野“每天十点前……”在 4 段叙述之后）
    LW_VOICE_TEXT_CUES = {
        "「每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」": "audio/voice/v_xu_a402_rule.mp3",
        "「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」": "audio/voice/v_shen_a405_catch.mp3",
        "「你姐那些话，你听不进去就不听。可你要是哪天自己的话也听不进去了，记得跟我说一声。我不劝你，我就陪你骂两句。」": "audio/voice/v_xu_a405_catch.mp3",
        "「你不用好起来，我才能叫你。你不好，也可以来。」": "audio/voice/v_lin_a405_catch.mp3",
        # 4-07 三结局核心台词（A1 / B1 / C1；E-0 各尾版复用同一原文）
        "「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」": "audio/voice/v_shen_a407_door.mp3",
        "「那就第二天再发。我又不催你。」": "audio/voice/v_xu_a407_nextday.mp3",
        "「这筐大的分得不对。」": "audio/voice/v_lin_a407_buttons.mp3",
    }

    # —— D-075 混音表：把草稿音频的实测响度拉到同一档 ——
    # 只做线性增益（relative_volume），不改文件、不重编码、不破坏循环接缝。
    # 实测（ebur128，2026-12-20）与目标：
    #   BGM -23 LUFS（BGM-C 的 L1/L2 保持原有 1.1 dB 层差） / 环境 -25 LUFS / 音效 -22 LUFS / 语音 -17 LUFS
    LW_AUDIO_MIX_DB = {
        "audio/drafts/bgm_dike_a_draft.mp3": -2.7,        # -20.3 → -23.0
        "audio/drafts/bgm_rel_b_draft.mp3": -3.1,         # -19.9 → -23.0
        "audio/drafts/bgm_night_low_l1_draft.mp3": 0.9,   # -23.9 → -23.0
        "audio/drafts/bgm_night_low_l2_draft.mp3": 0.9,   # -25.0 → -24.1（与 L1 同步，保留层差）
        "audio/drafts/amb_alley_night_draft.mp3": -3.0,   # -22.0 → -25.0
        "audio/drafts/amb_dike_wind_draft.mp3": -3.2,     # -21.8 → -25.0
        "audio/drafts/amb_night_low_draft.mp3": -3.0,     # -22.0 → -25.0
        "audio/drafts/amb_rain_draft.mp3": -2.7,          # -22.3 → -25.0
        "audio/drafts/amb_tailor_draft.mp3": 0.0,         # -25.0 → -25.0
        "audio/drafts/sfx_buttons_draft.mp3": -1.7,       # -20.3 → -22.0
        "audio/drafts/sfx_rain_umbrella_draft.mp3": -0.6, # -21.4 → -22.0
        "audio/drafts/sfx_sewing_draft.mp3": -1.8,        # -20.2 → -22.0
        "audio/voice/v_lin_a206_now.mp3": -2.5,           # -14.5 → -17.0
        "audio/voice/v_lin_a304_open.mp3": 0.2,           # -17.2 → -17.0
        "audio/voice/v_lin_a404_decline.mp3": -1.8,       # -15.2 → -17.0
        "audio/voice/v_lin_a404_offer.mp3": -1.9,         # -15.1 → -17.0
        "audio/voice/v_lin_a404_take.mp3": 0.4,           # -17.4 → -17.0
        "audio/voice/v_lin_a404_think.mp3": -0.9,         # -16.1 → -17.0
        "audio/voice/v_lin_a405_catch.mp3": -1.2,         # -15.8 → -17.0
        "audio/voice/v_lin_a407_buttons.mp3": -0.6,       # -16.4 → -17.0
        "audio/voice/v_shen_a405_catch.mp3": -1.6,        # -15.4 → -17.0
        "audio/voice/v_shen_a407_door.mp3": -0.1,         # -16.9 → -17.0
        "audio/voice/v_xu_a402_rule.mp3": 1.4,            # -18.4 → -17.0
        "audio/voice/v_xu_a405_catch.mp3": -0.7,          # -16.3 → -17.0
        "audio/voice/v_xu_a407_nextday.mp3": -2.3,        # -14.7 → -17.0
    }

    def lw_mix_volume(path):
        """按混音表返回 linear relative_volume（未登记的文件按 1.0，不动）。"""
        return 10 ** (LW_AUDIO_MIX_DB.get(path, 0.0) / 20.0)

    def lw_draft_audio_enabled():
        """设置项 SET-21：音乐/环境/音效草稿是否允许播放（默认开；可在设置里关闭）。"""
        return bool(getattr(persistent, "lw_draft_audio", True))

    def lw_draft_voice_enabled():
        """设置项 SET-22：角色语音草稿是否允许播放（默认开；可在设置里关闭）。"""
        return bool(getattr(persistent, "lw_draft_voice", True))

    def lw_set_maintenance_layer(maintenance):
        """按 mechanism-spec 的缓变规则调整 L2 旋律层；设置改动只发生在场景切换处。
        当前 bgm_l2 上挂的是单轨 BGM 草稿，缓降作用于整轨（占位近似，后续打磨分轨替换，D-060）。"""
        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            return
        target = 0.5 if maintenance >= 4 else 1.0
        renpy.music.set_volume(target, delay=5.0, channel="bgm_l2")

    def lw_stop_draft_audio(fadeout=0.0):
        """停止全部草稿音乐/环境层（不影响语音与系统音效通道）。"""
        for ch in ("bgm_l1", "bgm_l2", "bgm_l3", "amb"):
            try:
                renpy.music.stop(channel=ch, fadeout=fadeout)
            except Exception:
                pass
        try:
            store.lw_current_bgm_key = ""
            store.lw_current_amb_key = ""
        except Exception:
            pass

    def lw_stop_voice(fadeout=0.0):
        """停止当前角色语音（换场景或关闭语音时调用）。"""
        try:
            renpy.music.stop(channel="voice_ai", fadeout=fadeout)
        except Exception:
            pass

    def lw_sync_scene_audio(scene_key):
        """场景切换时同步草稿音频：按场景切 BGM-A / BGM-B，按场景切环境循环；换场景时停掉上一条语音。
        若设置里关闭了草稿音频，则停掉全部草稿音乐/环境声音。全程无声音也可正常阅读。"""
        lw_stop_voice(fadeout=0.0)

        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            lw_stop_draft_audio(fadeout=0.0)
            return

        bgm_key = LW_AUDIO_BGM_SCENES.get(scene_key, "bgm_dike_a")
        if bgm_key == "bgm_night_low":
            # BGM-C 双分层：L1 环境铺底 + L2 稀疏旋律（maintenance>=4 时 L2 缓降，见 lw_set_maintenance_layer）
            if (store.lw_current_bgm_key != bgm_key
                    or not renpy.music.get_playing(channel="bgm_l1")
                    or not renpy.music.get_playing(channel="bgm_l2")):
                renpy.music.stop(channel="bgm_l2", fadeout=0.0)
                renpy.music.play(LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"], channel="bgm_l1", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]))
                renpy.music.play(LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"], channel="bgm_l2", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"]))
                store.lw_current_bgm_key = bgm_key
        else:
            if store.lw_current_bgm_key != bgm_key or not renpy.music.get_playing(channel="bgm_l2"):
                if renpy.music.get_playing(channel="bgm_l1"):
                    renpy.music.stop(channel="bgm_l1", fadeout=0.0)
                renpy.music.play(LW_AUDIO_DRAFT_FILES[bgm_key], channel="bgm_l2", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[bgm_key]))
                store.lw_current_bgm_key = bgm_key

        # 维持成本缓变（读取当前叙事状态，仅场景切换处更新）
        lw_set_maintenance_layer(getattr(store, "inkv_maintenance", 2))

        amb_key = LW_AUDIO_AMBIENCE_SCENES.get(scene_key, "")
        if store.lw_current_amb_key != amb_key:
            if amb_key:
                renpy.music.play(LW_AUDIO_DRAFT_FILES[amb_key], channel="amb", loop=True, fadein=1.5,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[amb_key]))
            else:
                renpy.music.stop(channel="amb", fadeout=0.0)
            store.lw_current_amb_key = amb_key

    def lw_stop_all_audio():
        """「我现在需要离开」/试读结束：立即淡出全部剧情声音（含草稿音频与语音）。"""
        for ch in ("music", "bgm_l1", "bgm_l2", "bgm_l3", "amb", "sfx_daily", "voice_ai", "sound"):
            try:
                renpy.music.stop(channel=ch, fadeout=0.4)
            except Exception:
                pass

    def lw_play_voice(cue):
        """播放一条角色语音草稿（独立开关 SET-22，不依赖 SET-21）；字幕仍以正文为准。"""
        if not cue or not lw_draft_voice_enabled():
            return
        try:
            if renpy.loadable(cue):
                renpy.music.stop(channel="voice_ai", fadeout=0.0)
                renpy.music.play(cue, channel="voice_ai", loop=False,
                                 relative_volume=lw_mix_volume(cue))
        except Exception:
            pass

    def lw_voice_on_text(what):
        """按台词原文触发语音（character_callback 的 begin 事件调用；用于台词不在 knot 首句的情形）。"""
        cue = LW_VOICE_TEXT_CUES.get(what or "")
        if cue:
            lw_play_voice(cue)

    def lw_voice_text_callback(event, interact=True, **kwargs):
        if event == "begin":
            try:
                lw_voice_on_text(kwargs.get("what", ""))
            except Exception:
                pass

    def lw_audio_on_label(label_name, *args):
        """场景内中途起雨 / 短音效 / 角色语音草稿（由 label_callback 调用，D-066 / D-069）。"""
        # 语音：独立开关，不依赖 SET-21
        lw_play_voice(LW_VOICE_CUES.get(label_name))

        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            return

        if label_name in LW_AUDIO_RAIN_LABELS:
            rain_file = LW_AUDIO_DRAFT_FILES["amb_rain"]
            if renpy.music.get_playing(channel="amb") != rain_file:
                renpy.music.play(rain_file, channel="amb", loop=True, fadein=1.5,
                                 relative_volume=lw_mix_volume(rain_file))
                store.lw_current_amb_key = "amb_rain"

        amb_label_key = LW_AUDIO_AMBIENCE_LABELS.get(label_name)
        if amb_label_key and store.lw_current_amb_key != amb_label_key:
            renpy.music.play(LW_AUDIO_DRAFT_FILES[amb_label_key], channel="amb", loop=True, fadein=1.5,
                             relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[amb_label_key]))
            store.lw_current_amb_key = amb_label_key

        sfx_key = LW_AUDIO_SFX_LABELS.get(label_name)
        if sfx_key:
            try:
                if renpy.loadable(LW_AUDIO_DRAFT_FILES[sfx_key]):
                    renpy.music.play(LW_AUDIO_DRAFT_FILES[sfx_key], channel="sfx_daily", loop=False,
                                     relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[sfx_key]))
            except Exception:
                pass

    def lw_audio_label_callback(label, abnormal=False):
        try:
            lw_audio_on_label(label)
        except Exception:
            pass

init 999 python:
    if lw_audio_label_callback not in config.label_callbacks:
        config.label_callbacks.append(lw_audio_label_callback)
    if lw_voice_text_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(lw_voice_text_callback)

default lw_current_bgm_key = ""
default lw_current_amb_key = ""