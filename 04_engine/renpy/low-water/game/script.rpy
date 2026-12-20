# 《低水位》主流程（Phase 7 原型：最小可玩循环）
#
# 流程：标题 → 开场总警告 (L1) → 1-03《九点四十》(CW-04 提示卡) → CW-02 演示占位段落 (模板 B)
#       → 原型结束屏 → 返回标题
# 正式剧情脚本不在此文件；此文件只负责流程与引擎系统调用。
# 叙事文本唯一来源：01_narrative/ink/*.ink → ink_generated/*.rpy（生成物）。

# 设计预览分支：无背景场景的占位底改为暗水面（世界层）；「纸」只留给主角自己的记录
image bg paper = Solid("#0F171A")

label start:

    $ lw_apply_accessibility()
    scene bg paper

    # L1 开场总警告（含逐项清单入口、求助资源、现在离开）
    call screen lw_cw_intro
    if _return == "leave":
        return

    # 音频草稿占位（D-055）：原型 1-03 场景也播放 BGM-A 草稿（可设置关闭）
    $ lw_sync_scene_audio("proto_103")

    # 1-03《九点四十》：维持成本选择 → 暴露节奏选择 → 被理解质量反馈
    call lw_play_scene_103

    # 原型演示：CW-02 默认跳过 → 摘要 → 汇合（跳过与播放变量零差异；仅 flag_cwc02_played 不同）
    "（原型演示：接下来是 CW-02 跳过机制的占位段落，不是正式剧情。）"
    call lw_play_cw02_demo

    # 原型结束：淡出草稿音频
    $ lw_stop_all_audio()
    call screen lw_proto_end
    if _return == "restart":
        $ renpy.full_restart()
    return