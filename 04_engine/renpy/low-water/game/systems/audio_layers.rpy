# 《低水位》音频分层通道 + AI 生成临时音频接入（D-055 / D-060 / D-063 R1 / D-066 雨声扩用）
# 依据：03_audio/audio-plan.md（3 组 × 3 层 BGM、7 条无缝环境循环、SFX 清单）
#   - BGM 正式版分 L1 基础环境层 / L2 极简旋律层 / L3 事件层，叠加播放，不做单条整曲切换。
#   - maintenance 高（>=4）时 L2 在 5 秒内缓慢 −3dB（听感上“走远了一点”），不得出现可被读出的数值提示。
#
# 当前接入的是 AI 生成 · demo 临时资产（后续打磨逐步替换；详见 00_docs/asset-manifest.md、D-055 / D-060）：
#   - bgm_dike_a_draft.mp3：由 03_audio/drafts/ai-draft_bgm_dike_base.m4a 经 audio_pipeline.py R1 处理
#     （D-063：尾头 0.6s 交叉淡化无缝 59.4s、−20.3 LUFS、真峰值 −3.4 dBFS）。草稿是 L1+L2 单轨混音、没有分轨，
#     因此暂挂在 bgm_l2 通道上作整轨占位；maintenance >= 4 时的缓降会作用于整条草稿，属于近似，不是正式的“只降旋律层”。
#   - amb_rain_draft.mp3：由 03_audio/drafts/ai-draft_amb_rain.wav 经 audio_pipeline.py R1 处理
#     （D-063：0.35s 交叉淡化单位 ×9 = 133.857s 无缝平铺、−22.3 LUFS、真峰值 −3.1 dBFS；MP3 播放器层接缝待人工试听复核）。
#   - 草稿音频可在「阅读与内容设置 → 音频草稿（AI 生成 · 临时资产）」关闭；关闭后全程无声也能通关。
#   - 正式资产导入 03_audio/final/ 并登记 manifest 后，替换草稿路径并把 LW_AUDIO_AVAILABLE 置 True。

init 1 python:

    renpy.music.register_channel("bgm_l1", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l2", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l3", mixer="music", loop=False)
    renpy.music.register_channel("amb", mixer="music", loop=True)
    renpy.music.register_channel("sfx_daily", mixer="sfx", loop=False)

    # 最终音频资产（03_audio/final/）尚未导入；保持 False，避免把草稿当成正式音频。
    LW_AUDIO_AVAILABLE = False
    # AI 辅助草稿占位已接入 Ren'Py（运行期可播放，可被设置关闭）。
    LW_AUDIO_DRAFT_AVAILABLE = True

    LW_AUDIO_DRAFT_FILES = {
        "bgm_dike_a": "audio/drafts/bgm_dike_a_draft.mp3",
        "amb_rain": "audio/drafts/amb_rain_draft.mp3",
    }
    # 雨天环境草稿出现场景（AMB-06：2-03《梅雨》、3-03《四天》；D-066 增 3-01 的傍晚急雨段由 label 回调触发，见下）
    LW_AUDIO_RAIN_SCENES = ("a2_03", "a3_03")
    # 场景内中途起雨的 label（3-01《涨水》：「傍晚五点半，天忽然黑下来，下了一阵急雨」）
    LW_AUDIO_RAIN_LABELS = ("ink_a3_01_rain_and_umbrella",)

    def lw_draft_audio_enabled():
        """设置项：草稿音频是否允许播放（默认开；可在设置里关闭）。"""
        return bool(getattr(persistent, "lw_draft_audio", True))

    def lw_set_maintenance_layer(maintenance):
        """按 mechanism-spec 的缓变规则调整 L2 旋律层；设置改动只发生在场景切换处。
        当前 bgm_l2 上挂的是单轨 BGM-A 草稿，缓降作用于整轨（占位近似，后续打磨分轨替换，D-060）。"""
        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            return
        target = 0.5 if maintenance >= 4 else 1.0
        renpy.music.set_volume(target, delay=5.0, channel="bgm_l2")

    def lw_stop_draft_audio(fadeout=0.0):
        """停止全部草稿音乐/环境层（不影响系统音效通道）。草稿阶段默认立即停止（D-055）。"""
        for ch in ("bgm_l1", "bgm_l2", "bgm_l3", "amb"):
            try:
                renpy.music.stop(channel=ch, fadeout=fadeout)
            except Exception:
                pass

    def lw_sync_scene_audio(scene_key):
        """场景切换时同步草稿音频：启动/保持 BGM-A 草稿；雨景开/关雨天环境草稿。
        若设置里关闭了草稿音频，则停掉全部草稿声音。全程无声音也可正常阅读。"""
        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            lw_stop_draft_audio(fadeout=0.0)
            return

        # BGM-A 草稿：已播放则保持，不重复从头开始
        if not renpy.music.get_playing(channel="bgm_l2"):
            renpy.music.play(LW_AUDIO_DRAFT_FILES["bgm_dike_a"], channel="bgm_l2", loop=True, fadein=2.0)

        # 维持成本缓变（读取当前叙事状态，仅场景切换处更新）
        lw_set_maintenance_layer(getattr(store, "inkv_maintenance", 2))

        # 雨天环境草稿
        if scene_key in LW_AUDIO_RAIN_SCENES:
            if not renpy.music.get_playing(channel="amb"):
                renpy.music.play(LW_AUDIO_DRAFT_FILES["amb_rain"], channel="amb", loop=True, fadein=1.5)
        else:
            if renpy.music.get_playing(channel="amb"):
                # 草稿阶段：离开雨景时直接停雨天环境草稿（无淡出；正式音频再细化）
                renpy.music.stop(channel="amb", fadeout=0.0)

    def lw_stop_all_audio():
        """「我现在需要离开」/试读结束：立即淡出全部剧情声音（含草稿音频）。"""
        for ch in ("music", "bgm_l1", "bgm_l2", "bgm_l3", "amb", "sfx_daily", "sound"):
            try:
                renpy.music.stop(channel=ch, fadeout=0.4)
            except Exception:
                pass

    def lw_audio_on_label(label_name, *args):
        """场景内中途起雨：3-01《涨水》rain_and_umbrella 起播雨天环境草稿；离场时由下一场景入口停止（D-066）。"""
        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            return
        if label_name in LW_AUDIO_RAIN_LABELS:
            if not renpy.music.get_playing(channel="amb"):
                renpy.music.play(LW_AUDIO_DRAFT_FILES["amb_rain"], channel="amb", loop=True, fadein=1.5)

    def lw_audio_label_callback(label, abnormal=False):
        try:
            lw_audio_on_label(label)
        except Exception:
            pass

init 999 python:
    if lw_audio_label_callback not in config.label_callbacks:
        config.label_callbacks.append(lw_audio_label_callback)
