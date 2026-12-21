# 《低水位》主流程入口（D-084）
#
#   · 主菜单「开始」→ Start() → label start → jump lw_reading_start
#     完整四幕：1-01～1-08 / 2-01～2-09 / 3-01～3-09 / 4-01～4-08（33 个正式场景 + 示例场景 1-03，7 个结局）
#   · 旧 Phase 6 最小原型循环（1-03《九点四十》+ CW-02 演示占位 → 「原型演示结束」）自 D-084 起
#     不再挂主菜单，只保留给自动化测试 t01～t14（label lw_proto_start）。
# 正式剧情脚本不在此文件；此文件只负责流程与引擎系统调用。
# 叙事文本唯一来源：01_narrative/ink/*.ink → ink_generated/*.rpy（生成物）。

# 设计预览分支：无背景场景的占位底改为暗水面（世界层）；「纸」只留给主角自己的记录
image bg paper = Solid("#0F171A")


# 主菜单「开始」：进入完整四幕试读（D-084 修复：此前 Start() 误指向 Phase 6 最小原型循环，两分钟即到「原型演示结束」）
label start:
    jump lw_reading_start


# 旧 Phase 6 最小可玩循环（仅自动化测试使用；主菜单不再提供入口）
label lw_proto_start:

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
