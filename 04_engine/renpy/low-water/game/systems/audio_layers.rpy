# 《低水位》音频分层通道（Phase 7 骨架；原型阶段没有任何音频资产，全部为 no-op）
# 依据：03_audio/audio-plan.md（3 组 × 3 层 BGM、7 条无缝环境循环、SFX 清单）
#   - BGM 分 L1 基础环境层 / L2 极简旋律层 / L3 事件层，叠加播放，不做单条整曲切换。
#   - maintenance 高（>=4）时 L2 在 5 秒内缓慢 −3dB（听感上“走远了一点”），不得出现可被读出的数值提示。

init 1 python:

    renpy.music.register_channel("bgm_l1", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l2", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l3", mixer="music", loop=False)
    renpy.music.register_channel("amb", mixer="music", loop=True)
    renpy.music.register_channel("sfx_daily", mixer="sfx", loop=False)

    # 原型阶段没有音频文件；导入 03_audio/final/ 的资产并登记 asset-manifest 后改为 True。
    LW_AUDIO_AVAILABLE = False

    def lw_set_maintenance_layer(maintenance):
        """按 mechanism-spec 的缓变规则调整 L2 旋律层；无音频资产时 no-op。设置改动只发生在场景切换处。"""
        if not LW_AUDIO_AVAILABLE:
            return
        target = 0.5 if maintenance >= 4 else 1.0
        renpy.music.set_volume(target, delay=5.0, channel="bgm_l2")

    def lw_stop_all_audio():
        """「我现在需要离开」：立即淡出全部剧情声音（无音频资产时安全 no-op）。"""
        for ch in ("music", "bgm_l1", "bgm_l2", "bgm_l3", "amb", "sfx_daily", "sound"):
            try:
                renpy.music.stop(channel=ch, fadeout=0.4)
            except Exception:
                pass