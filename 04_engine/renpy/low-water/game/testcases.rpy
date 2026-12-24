# 《低水位》原型自动化验收用例（Ren'Py 内置 test 框架，替换 SDK 模板的 default 用例）
# 运行：renpy.sh 04_engine/renpy/low-water test <用例名>
# 截图输出：04_engine/renpy/low-water/tests/screenshots/
# 用例对应 00_docs/prototype-brief.md 的 PB 项，结果记录在 00_docs/phase7-report.md。

# 冒烟：启动 → 主菜单 → 开始 → 开场警告
# 首用例先把 persistent 偏好重置为默认（100% 黑体），保证全量或单跑都从确定状态开始（D-044）
testcase lw_t01_boot:
    $ persistent.lw_font_scale = 100
    $ persistent.lw_line_spacing = 1.6
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_text_speed = 40
    $ persistent.lw_auto_forward = 0
    $ persistent.lw_reduce_motion = True
    $ persistent.lw_skip_enabled = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_note_auto = True
    $ persistent.lw_draft_audio = True
    $ persistent.lw_dev_panel = False
    $ lw_apply_accessibility()
    $ _test.transition_timeout = 0.05
    pause 2.0
    screenshot "01-main-menu"
    run Start("lw_proto_start")
    pause 0.8
    pause 1.0
    assert screen "lw_cw_intro"
    screenshot "02-cw-intro"


# PB-05/06/09 路径 A（如实 / 高暴露）：1-03 全如实 → 状态 0 / 2 / 1；CW-02 默认跳过并显示摘要
testcase lw_t02_honest:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "开始前查看完整内容清单"
    pause 0.5
    assert screen "lw_cw_list"
    screenshot "03-cw-list"
    click "返回"
    pause 0.5
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    screenshot "04-prompt-103"
    click "继续"
    pause 1.2
    screenshot "04b-dialogue"
    advance until screen "choice" timeout 20
    pause 0.3
    screenshot "05-choice-q1"
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 0 and inkv_accuracy_sister == 0
    click "在贴标签"
    pause 0.3
    advance until screen "choice" timeout 20
    pause 0.3
    screenshot "06-choice-q2"
    click "中午的面"
    pause 0.3
    advance until screen "choice" timeout 20
    pause 0.3
    screenshot "07-choice-q3"
    click "这周我想自己待着"
    pause 0.3
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 0 and inkv_exposure_sister == 2 and inkv_accuracy_sister == 1
    screenshot "08-prompt-cw02"
    click "按设置跳过（显示摘要）"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.4
    screenshot "09-proto-end"
    $ assert inkv_maintenance == 0 and inkv_exposure_sister == 2 and inkv_accuracy_sister == 1
    $ assert flag_cwc02_played == False and inkv_cw02_demo_seen == 1


# PB-04/10 路径 B（表演 / 高维持成本）：选项收缩 + 无理解反馈；CW-02 允许播放路径
testcase lw_t03_perform:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw02_allow_play = True
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_cw04_mode = "play"
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "继续"
    pause 0.6
    advance until screen "choice" timeout 20
    click "没干嘛，看电视呢"
    pause 0.3
    advance until screen "choice" timeout 20
    click "楼下的炒粉"
    pause 0.3
    advance until screen "choice" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 4
    screenshot "10-choice-q3-contracted"
    click "「好。」"
    pause 0.3
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.3
    screenshot "11-prompt-cw02-allow-play"
    click "播放这段"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 5 and inkv_exposure_sister == 0 and inkv_accuracy_sister == 0
    $ assert flag_cwc02_played == True and inkv_cw02_demo_seen == 1


# PB-07/08/11 跳过路径：1-03 在提示卡选择跳过（摘要卡）；CW-02 跳过且不看摘要；再验证「我现在需要离开」
testcase lw_t04_skip_and_leave:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = False
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "跳过这段"
    pause 0.5
    screenshot "12-skipped-note-103"
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 0
    click "继续"
    pause 0.6
    advance until screen "lw_scene_prompt_cw02" timeout 20
    pause 0.3
    assert screen "lw_scene_prompt_cw02"
    screenshot "13-prompt-cw02-no-summary"
    click "按设置跳过（不看摘要）"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.3
    $ assert flag_cwc02_played == False and inkv_cw02_demo_seen == 1
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 0 and inkv_accuracy_sister == 0
    # 「我现在需要离开」：直接 Show 离开层，验证画面与返回
    run Show("lw_leave")
    pause 0.5
    assert screen "lw_leave"
    screenshot "14-leave"
    click "继续刚才的地方"
    pause 0.4
    assert screen "lw_proto_end"


# SET-01~15 设置面板与求助资源页：从主菜单打开设置、改字号/字体即时生效、恢复默认、资源页
testcase lw_t05_settings:
    $ _test.transition_timeout = 0.05
    pause 1.5
    click "阅读与内容设置"
    pause 0.6
    assert screen "lw_settings"
    screenshot "15-settings"
    click "150%"
    pause 0.5
    click "宋体"
    pause 0.5
    $ assert persistent.lw_font_scale == 150 and persistent.lw_font_choice == "serif"
    screenshot "16-settings-150pct-serif"
    click "100%"
    pause 0.4
    click "黑体"
    pause 0.4
    $ assert persistent.lw_font_scale == 100 and persistent.lw_font_choice == "sans"
    click "返回"
    pause 0.5
    assert not screen "lw_settings"
    click "求助资源"
    pause 0.6
    assert screen "lw_resources"
    screenshot "17-resources"
    click "返回"
    pause 0.5
    assert not screen "lw_resources"
    screenshot "18-main-menu-after"


# 设置面板下半部（音量、内容与安全选项）截图检查
testcase lw_t06_settings_bottom:
    $ _test.transition_timeout = 0.05
    pause 1.5
    click "阅读与内容设置"
    pause 0.6
    drag pos (1134, 200) to pos (1134, 600) steps 20
    pause 0.6
    screenshot "19-settings-scrolled"
    drag pos (1134, 200) to pos (1134, 600) steps 20
    pause 0.6
    drag pos (1134, 200) to pos (1134, 600) steps 20
    pause 0.6
    drag pos (1134, 200) to pos (1134, 600) steps 20
    pause 0.6
    screenshot "20-settings-bottom"


# CW-04 模式：设置「跳过并显示摘要」→ 提示卡不再出现，直接显示摘要卡
testcase lw_t07_cw04_skip_summary:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "skip_summary"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_skipped_note"
    screenshot "21-cw04-skip-summary"
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 0 and inkv_accuracy_sister == 0
    click "继续"
    pause 0.5
    advance until screen "lw_scene_prompt_cw02" timeout 20
    pause 0.3
    assert screen "lw_scene_prompt_cw02"


# 场景前提示卡关闭：CW-04 直接进入正文（不弹提示卡）
testcase lw_t08_prompt_cards_off:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 1.0
    assert not screen "lw_scene_prompt_103"
    screenshot "22-prompt-off-first-line"
    advance until screen "choice" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 2
    screenshot "23-prompt-off-choice-q1"


# PB-02 路径 R3 中途如实（表演 / 如实 / q3 拒绝）：终态 2 / 2 / 1（与 routes.py R3 一致）
testcase lw_t10_midtruth:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "继续"
    pause 0.6
    advance until screen "choice" timeout 20
    click "没干嘛，看电视呢"
    pause 0.3
    advance until screen "choice" timeout 20
    click "中午的面"
    pause 0.3
    advance until screen "choice" timeout 20
    click "这周我想自己待着"
    pause 0.3
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 2 and inkv_accuracy_sister == 1
    click "按设置跳过（显示摘要）"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 2 and inkv_accuracy_sister == 1
    $ assert flag_cwc02_played == False


# PB-02 路径 R4 q3 拒绝·低暴露（如实 / 撒谎 / q3 拒绝）：终态 2 / 1 / 0（与 routes.py R4 一致）
testcase lw_t11_q3_decline_low_exposure:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "继续"
    pause 0.6
    advance until screen "choice" timeout 20
    click "在贴标签"
    pause 0.3
    advance until screen "choice" timeout 20
    click "楼下的炒粉"
    pause 0.3
    advance until screen "choice" timeout 20
    click "这周我想自己待着"
    pause 0.3
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 1 and inkv_accuracy_sister == 0
    click "按设置跳过（显示摘要）"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_sister == 1 and inkv_accuracy_sister == 0
    $ assert flag_cwc02_played == False


# PB-02 路径 R5 q3 答应（如实 / 如实 / q3 答应）：终态 1 / 1 / 0（与 routes.py R5 一致）
testcase lw_t12_q3_accept:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "继续"
    pause 0.6
    advance until screen "choice" timeout 20
    click "在贴标签"
    pause 0.3
    advance until screen "choice" timeout 20
    click "中午的面"
    pause 0.3
    advance until screen "choice" timeout 20
    click "好。」"
    pause 0.3
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 1 and inkv_exposure_sister == 1 and inkv_accuracy_sister == 0
    click "按设置跳过（显示摘要）"
    pause 0.5
    advance until screen "lw_proto_end" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 1 and inkv_exposure_sister == 1 and inkv_accuracy_sister == 0
    $ assert flag_cwc02_played == False


# PB-09 无障碍极端档 2：175% 字号 + 宋体 + 行距 1.8 → 对话与选项仍完整可读
testcase lw_t13_font175:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 175
    $ persistent.lw_font_choice = "serif"
    $ persistent.lw_line_spacing = 1.8
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_text_speed = 0
    $ lw_apply_accessibility()
    $ assert style.say_dialogue.size == 42 and style.lw_choice_text.size == 42
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    screenshot "27-intro-175pct-serif"
    click "我准备好了，开始"
    pause 1.2
    advance
    pause 1.2
    screenshot "28-dialogue-175pct-serif"
    advance until screen "choice" timeout 30
    pause 0.4
    screenshot "29-choice-175pct-serif"
    $ persistent.lw_text_speed = 40
    $ lw_apply_accessibility()


# PB-08 基础体验：快存/快读往返、回滚还原变量、自动推进设置、文本历史、跳过已读默认关
testcase lw_t14_pb08:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 100
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_line_spacing = 1.6
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_auto_forward = 0
    $ persistent.lw_skip_enabled = False
    $ lw_apply_accessibility()
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_scene_prompt_103"
    click "继续"
    pause 0.6
    advance until screen "choice" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 2
    click "在贴标签"
    pause 0.5
    # 此时在 q1_truth 第一句对话（快捷栏可见）：maintenance 已由 2 → 1
    $ assert inkv_maintenance == 1
    assert screen "say"
    # —— 文本历史 ——
    click "历史"
    pause 0.8
    assert screen "history"
    screenshot "32-history"
    click "返回"
    pause 0.8
    assert not screen "history"
    # —— 快存（QuickSave 不改变交互，用 run 触发；click 会等待交互变化而超时） ——
    run QuickSave()
    pause 0.9
    $ assert renpy.can_load("quick-1")
    # 继续走到 q2 选择，再选「楼下的炒粉」使 maintenance 2
    advance until screen "choice" timeout 20
    pause 0.3
    $ assert inkv_maintenance == 1
    click "楼下的炒粉"
    pause 0.5
    $ assert inkv_maintenance == 2
    # —— 快读：回到快存时的对话（maintenance 1）；真实 UI 的「快读」会弹确认框，测试里用 confirm=False 直达 ——
    run QuickLoad(confirm=False)
    pause 1.8
    $ assert inkv_maintenance == 1
    assert screen "say"
    screenshot "30-after-quickload"
    # —— 回滚 1 次：从 q1_truth 第一句退回 q1 选择（maintenance 回到 2） ——
    click "回退"
    pause 0.6
    assert screen "choice"
    $ assert inkv_maintenance == 2
    screenshot "31-after-rollback"
    # —— 自动推进设置：慢=22 / 中=15 / 关=None ——
    $ persistent.lw_auto_forward = 2
    $ lw_apply_accessibility()
    $ assert preferences.afm_enable == True and preferences.afm_time == 15
    $ persistent.lw_auto_forward = 0
    $ lw_apply_accessibility()
    $ assert preferences.afm_enable == False
    # —— 跳过已读：默认关；开启后只跳已读、不跳未读 ——
    $ assert persistent.lw_skip_enabled == False and config.allow_skipping == False
    $ persistent.lw_skip_enabled = True
    $ lw_apply_accessibility()
    $ assert config.allow_skipping == True and preferences.skip_unseen == False
    $ persistent.lw_skip_enabled = False
    $ lw_apply_accessibility()
    $ assert config.allow_skipping == False


# 复原所有 persistent 设置为出厂默认（跑完测试后收尾用）
testcase lw_t99_reset_defaults:
    $ persistent.lw_font_scale = 100
    $ persistent.lw_line_spacing = 1.6
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_text_speed = 40
    $ persistent.lw_auto_forward = 0
    $ persistent.lw_reduce_motion = True
    $ persistent.lw_skip_enabled = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_note_auto = True
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_dev_panel = False
    $ lw_apply_accessibility()
    $ assert persistent.lw_cw04_mode == "play" and persistent.lw_prompt_cards == True


# 无障碍极端档：150% 字号 + 宋体 + 关提示卡 → 对话与选项仍完整可读（PB-12）
testcase lw_t09_big_font:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 150
    $ persistent.lw_font_choice = "serif"
    $ persistent.lw_line_spacing = 1.8
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = False
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ lw_apply_accessibility()
    pause 1.5
    run Start("lw_proto_start")
    pause 0.8
    pause 0.8
    assert screen "lw_cw_intro"
    screenshot "24-intro-150pct-serif"
    click "我准备好了，开始"
    pause 1.2
    advance
    pause 1.0
    screenshot "25-dialogue-150pct-serif"
    advance until screen "choice" timeout 25
    pause 0.4
    screenshot "26-choice-150pct-serif"



# Phase 7.2 交互接入冒烟：主菜单「试读正式剧本」→ L1 总警告 → 章节卡 → 1-01《水位标尺》→ 首个选项
testcase lw_t15_reading_smoke:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_show_cast_intro = False   # D-110：本用例只验证四幕试读路径，前引与人物卡由 t85 覆盖
    pause 1.5
    click "开始"
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_chapter_card"
    screenshot "34-chapter-card-1"
    click "继续"
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "35-reading-1-01-choice"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0
    click "走堤上"
    pause 0.5
    advance until screen "choice" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0
    screenshot "36-reading-1-01-choice2"


# Phase 7.2 第二幕收尾冒烟（D-039）：以预设状态依次进入 2-07 / 2-08 / 2-09 三个生成的 Ren'Py 场景
label lw_test_act2_tail_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 1
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = True
    call expression "ink_a2_07_entry" from _lw_test_t16_07
    call expression "ink_a2_08_entry" from _lw_test_t16_08
    call expression "ink_a2_09_entry" from _lw_test_t16_09
    return

testcase lw_t16_act2_tail_smoke:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_act2_tail_start")
    pause 1.0
    # 2-07 两点十七分（风味选择，不结算）
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "37-t16-2-07-choice"
    click "接过车把，骑一圈。"
    pause 0.3
    # 2-08 提前的勾（flag_faked_ticks=True；① 说实话可达：exposure_A 2→3，maintenance=1 → 判定 2）
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "38-t16-2-08-choice"
    click "「姐，那些勾是我提前打的。我其实……有些天没按上面来。」"
    pause 0.5
    advance until screen "choice" timeout 40
    pause 0.3
    $ assert inkv_exposure_A == 3 and inkv_accuracy_A == 2 and inkv_maintenance == 1
    # 2-09 蝉（W-1）：exposure_A=3 → 姐姐家选项为具体文案；选 ② 跟许野（exposure_B=0 → 简略文案）
    assert screen "choice"
    screenshot "39-t16-2-09-choice"
    click "跟许野出去。"
    pause 0.4
    $ assert inkv_weight_B == 2 and inkv_weight_A == 0 and inkv_weight_C == 0
    advance until screen "main_menu" timeout 40


# Phase 7.2 第三幕开篇冒烟（D-040）：3-01《涨水》① → exposure_B +1；3-02《占线》M=2 走 解释 / 解释 / 设限 / 如实（accuracy_A=0，维持策略失效）
label lw_test_act3_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = True
    call expression "ink_a3_01_entry" from _lw_test_t17_01
    call expression "ink_a3_02_entry" from _lw_test_t17_02
    return

testcase lw_t17_act3_smoke:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_act3_start")
    pause 1.0
    # 3-01 涨水：maintenance=2 → 三个选项（①「我看见了……」可见）
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "40-t17-3-01-choice"
    click "「我看见了。……就是不想点开。」"
    pause 0.5
    $ assert inkv_exposure_B == 1
    # 3-02 占线 第一通（maintenance=2 → 三个选项）：走“解释”
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "41-t17-3-02-call1-choice"
    click "「姐，馆里不淹。沙袋都垒到胸口了，老吴一个人看不过来。」"
    pause 0.3
    # 第二通：再走“解释”
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    click "「姐，馆里真没事。书都在二楼，沙袋也垒好了。你不用过来。」"
    pause 0.3
    # 第三通：走“设限”（姐姐说“姐不打了”，10 分钟后微信找补）
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    click "「姐，我知道你担心。可你一天打四五个电话，我别的什么也干不了。」"
    pause 0.3
    # 第四通（她还是打来了）：如实 → accuracy_A=0 → 姐姐进入“修理 / 更急”的回应
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "42-t17-3-02-call4-choice"
    click "「姐，我这两天其实……不太好。说不上来哪儿不好。就是提不起劲。」"
    pause 0.4
    $ assert inkv_exposure_B == 1 and inkv_maintenance == 2 and inkv_exposure_A == 0
    advance until screen "main_menu" timeout 60


# 第三幕 3-02 选项收缩极端演示（D-040）：maintenance=5 → 四通电话各只剩 1 个选项
label lw_test_act3_shrink_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 5
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = True
    call expression "ink_a3_02_entry" from _lw_test_t18_02
    return

testcase lw_t18_act3_shrink:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_act3_shrink_start")
    pause 1.0
    # 第一通：maintenance=5 → 只剩「嗯。我去一趟就回。」
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "43-t18-3-02-shrink-call1"
    click "「嗯。我去一趟就回。」"
    pause 0.3
    advance until screen "choice" timeout 40
    pause 0.3
    click "「吃了。真吃了。玉米还有一根。」"
    pause 0.3
    advance until screen "choice" timeout 40
    pause 0.3
    click "「不用了。房东阿姨在楼下。有事她会喊我。」"
    pause 0.3
    # 第四通：只剩「嗯。挺好的。」
    advance until screen "choice" timeout 40
    pause 0.3
    assert screen "choice"
    screenshot "44-t18-3-02-shrink-call4"
    click "「嗯。挺好的。」"
    pause 0.4
    $ assert inkv_maintenance == 5 and inkv_exposure_B == 1
    advance until screen "main_menu" timeout 60


# 第三幕 3-03《四天》B-转折冒烟（D-041）：exposure_B=1 / maintenance=2 → ① 说出口 → exposure_B 1→2，accuracy_B 判定 2
label lw_test_act3_turn_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    call expression "ink_a3_03_entry" from _lw_test_t19_03
    return

testcase lw_t19_act3_turn:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_act3_turn_start")
    pause 1.0
    # 3-03 四天：exposure_B=1 / maintenance=2 → 三个选项（①「我不能再这样待下去了。」可见）
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "45-t19-3-03-choice"
    click "「我不能再这样待下去了。」"
    pause 0.5
    screenshot "46-t19-3-03-turn-response"
    # b_honest 先显示两行台词，随后才执行 accuracy_B 判定 → 推进两次再断言
    advance
    pause 0.3
    advance
    pause 0.3
    $ assert inkv_exposure_B == 2 and inkv_accuracy_B == 2 and inkv_maintenance == 2 and inkv_flag_sank == False
    advance until screen "main_menu" timeout 60


# 第三幕 3-03《四天》② 附和 + 门槛（D-041）：exposure_B=0 → ① 不出现（“你张了张嘴，没出声。”）；「嗯。挺好的。」→ maintenance -1 + flag_sank
label lw_test_act3_sank_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    call expression "ink_a3_03_entry" from _lw_test_t20_03
    return

testcase lw_t20_act3_sank:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_act3_sank_start")
    pause 1.0
    # 3-03 四天：exposure_B=0 → ① 不出现，选项前显示“你张了张嘴，没出声。”，只剩 ② 与 ③ 两个选项
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "47-t20-3-03-choice-no-honest"
    click "「嗯。挺好的。」"
    pause 0.5
    screenshot "48-t20-3-03-agree"
    $ assert inkv_maintenance == 1 and inkv_flag_sank == True and inkv_exposure_B == 0 and inkv_accuracy_B == 0
    advance until screen "main_menu" timeout 60


# 第三幕 3-04《关着的门》C-转折冒烟（D-044；D-045 起含 5 处微选项 + 此刻手记词条）：exposure_C=1 / maintenance=2 → ① 敲门 → exposure_C 1→2，accuracy_C 判定 2
label lw_test_act3_cdoor_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    call expression "ink_a3_04_entry" from _lw_test_t21_04
    $ assert inkv_exposure_C == 2 and inkv_accuracy_C == 2 and inkv_maintenance == 2
    $ assert lw_note_lines() == ["屋里一股潮气", "手里空了", "她说“怕就对了”"]
    return

testcase lw_t21_act3_cdoor:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_cdoor_start")
    pause 1.0
    # 3-04 关着的门（D-045 微选项 1~4 在前，主选项在后）：exposure_C=1 → 主选项 3 个（① 敲门可见）
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把包带在手腕上绕了一圈。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（凑近看了一眼门缝。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（顺着她的话，往卷帘门上看了一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（抬头看了一眼堤上的水尺。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "49-t21-3-04-choice"
    click "（抬手，敲了三下门。）"
    pause 0.5
    screenshot "50-t21-3-04-door-open"
    # tail 的微选项 5
    advance until screen "choice" timeout 120
    pause 0.2
    click "（在门口又站了一会儿。）"
    advance until screen "main_menu" timeout 120


# 第三幕 3-04《关着的门》门槛与②走向（D-044；D-045 起含微选项）：exposure_C=0 → ① 不出现（收缩旁白“你连敲门的理由都想不出来。”）；「（没敲，转身走了。）」→ 无变化
label lw_test_act3_cdoor_gate_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    call expression "ink_a3_04_entry" from _lw_test_t22_04
    $ assert inkv_exposure_C == 0 and inkv_accuracy_C == 0 and inkv_exposure_B == 0 and inkv_exposure_A == 0 and inkv_maintenance == 2
    $ assert lw_note_lines() == ["包里那包扣子", "水又退了一指", "堤上坐到天黑"]
    return

testcase lw_t22_act3_cdoor_gate:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_cdoor_gate_start")
    pause 1.0
    # 3-04 关着的门：先过 4 处微选项，再到主选项（exposure_C=0 → ① 不出现，只剩 ② 与 ③ 两个选项）
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把包往肩上挪了挪。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（退后一步，看了看旁边的杂货铺。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没接话，把帆布包往身后挪了挪。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把帆布包换了个肩。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "51-t22-3-04-choice-shrink"
    click "（没敲，转身走了。）"
    pause 0.5
    screenshot "52-t22-3-04-leave"
    advance until screen "choice" timeout 120
    pause 0.2
    click "（回头看了一眼堤上的水尺。）"
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-045 试点：3-04《关着的门》「此刻手记」+ 微选项（非数值词条 + 玩家自述）
# ===========================================================================
label lw_test_note_pilot_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    $ lw_note_reset()
    call expression "ink_a3_04_entry" from _lw_test_t23_04
    $ assert inkv_exposure_C == 2 and inkv_accuracy_C == 2 and inkv_maintenance == 2
    $ assert lw_note_lines() == ["屋里一股潮气", "手里空了", "她说“怕就对了”"]
    $ assert inkv_note_self == "还行"
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    return

testcase lw_t23_note_card:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_note_pilot_start")
    pause 1.0
    # 1) 场景开始三行词条已由 ink 写入
    $ assert lw_note_lines() == ["昨晚没睡实", "包里那包扣子", "手有点凉"]
    # 1b) 无障碍极端档：175% 字号 + 宋体，便签撑开不截断
    $ persistent.lw_font_scale = 175
    $ persistent.lw_font_choice = "serif"
    $ lw_apply_accessibility()
    pause 0.3
    click "此刻"
    pause 0.4
    assert screen "lw_note_card"
    screenshot "53b-t23-note-card-175"
    click "合上"
    pause 0.3
    $ persistent.lw_font_scale = 100
    $ persistent.lw_font_choice = "sans"
    $ lw_apply_accessibility()
    pause 0.3
    # 2) 点右上角「此刻」打开便签（无数字 / 无条 / 无好坏色）
    click "此刻"
    pause 0.4
    assert screen "lw_note_card"
    # D-079 回归：纸色便签（LW_RECORD_CARD）上的记录层字色对比度须达标（墨色 ≥ 7:1、选中水色 ≥ 4.5:1）
    $ assert lw_color_contrast(LW_RECORD_INK, LW_RECORD_CARD) >= 7.0
    $ assert lw_color_contrast(LW_RECORD_ACCENT, LW_RECORD_CARD) >= 4.5
    screenshot "53-t23-note-card-start"
    # 3) 玩家自述：点词卡「不太行」→ 再自由写「还行」→ 写下
    click "不太行"
    pause 0.2
    $ assert inkv_note_self == "不太行"
    $ lw_note_self_buf = "还行"
    pause 0.2
    click "写下"
    pause 0.2
    $ assert inkv_note_self == "还行"
    screenshot "54-t23-note-card-self"
    click "合上"
    pause 0.3
    assert not screen "lw_note_card"
    # 4) 微选项（只回报观察 / 身体动作，不改任何变量）
    advance until screen "choice" timeout 60
    pause 0.2
    screenshot "55-t23-micro-choice"
    click "（把包带在手腕上绕了一圈。）"
    $ assert lw_note_lines() == ["昨晚没睡实", "包里那包扣子", "手有点凉"] and inkv_exposure_C == 1 and inkv_maintenance == 2
    advance until screen "choice" timeout 60
    pause 0.2
    click "（凑近看了一眼门缝。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（顺着她的话，往卷帘门上看了一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（抬头看了一眼堤上的水尺。）"
    $ assert inkv_exposure_C == 1 and inkv_maintenance == 2 and inkv_accuracy_C == 0
    # 5) 主选项 ① 敲门 → 词条整组改写 → 自动翻开 1.6 秒截图
    $ persistent.lw_note_auto = True
    advance until screen "choice" timeout 60
    pause 0.3
    click "（抬手，敲了三下门。）"
    advance until eval lw_note_flash_alive() timeout 60
    pause 0.1
    screenshot "56-t23-note-flash"
    $ assert lw_note_lines() == ["屋里一股潮气", "手里空了", "她说“怕就对了”"]
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    $ persistent.lw_note_auto = True
    # 6) tail 微选项 5，读完回标题
    advance until screen "choice" timeout 120
    pause 0.2
    click "（在门口又站了一会儿。）"
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-051 第三幕 3-05《巡堤》B-3：硬编码收缩旁白 + ② exposure_B+1 / ③ 沉默
#   新密度：主选项 2 个可选（“好”只作收缩旁白）+ 6 处微选项 + 此刻手记 3 组词条 + note_self 引用
# ===========================================================================
label lw_test_act3_patrol_stay_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = False
    $ inkv_note_1 = ""
    $ inkv_note_2 = ""
    $ inkv_note_3 = ""
    $ inkv_note_4 = ""
    $ inkv_note_5 = ""
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    $ persistent.lw_note_auto = False
    call expression "ink_a3_05_entry" from _lw_test_t24_05
    $ assert inkv_exposure_B == 2 and inkv_weight_B == 0 and inkv_accuracy_B == 0 and inkv_maintenance == 2
    $ assert inkv_exposure_A == 0 and inkv_exposure_C == 0 and inkv_accuracy_A == 0 and inkv_accuracy_C == 0
    $ assert lw_note_lines() == ["风里有水腥气", "脚边放着一瓶水", "他说“行”"]
    $ assert inkv_note_self == "还撑得住"
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    return

testcase lw_t24_act3_patrol:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_patrol_stay_start")
    pause 1.0
    $ assert lw_note_lines() == ["刚躺下", "手机亮了一下", "许野在楼下等"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把门在身后带上，摸黑锁好。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（扶着石阶边上的铁链往上走。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（先看了一眼水尺。）"
    $ assert lw_note_lines() == ["手电光扫过水面", "风里有水腥气", "水尺露着半截"] and inkv_exposure_B == 1
    # 堤顶词条已整组改写，打开便签截图
    click "此刻"
    pause 1.0
    assert screen "lw_note_card"
    screenshot "57-t24-3-05-note-dike"
    click "合上"
    pause 0.3
    advance until screen "choice" timeout 60
    pause 0.2
    click "（接过水，拧开喝了一口。）"
    # 主选项：收缩旁白常显（“好”不可选），只剩 ② 与 ③ 两个选项
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "58-t24-3-05-choice"
    click "「你去吧，我留在这儿。」"
    pause 0.5
    screenshot "59-t24-3-05-stay"
    advance until screen "choice" timeout 120
    pause 0.2
    $ assert lw_note_lines() == ["风里有水腥气", "脚边放着一瓶水", "他说“行”"]
    $ assert inkv_exposure_B == 2 and inkv_weight_B == 0 and inkv_accuracy_B == 0
    click "（往水尺那边看了一眼。）"
    advance until screen "choice" timeout 120
    pause 0.2
    click "（在上楼前跺了跺鞋上的泥。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


label lw_test_act3_patrol_silent_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = True
    $ inkv_note_1 = ""
    $ inkv_note_2 = ""
    $ inkv_note_3 = ""
    $ inkv_note_4 = ""
    $ inkv_note_5 = ""
    $ lw_note_reset()
    $ inkv_note_self = "不太行"
    $ persistent.lw_note_auto = False
    call expression "ink_a3_05_entry" from _lw_test_t25_05
    $ assert inkv_exposure_B == 0 and inkv_weight_B == 0 and inkv_accuracy_B == 0 and inkv_maintenance == 2
    $ assert inkv_exposure_A == 0 and inkv_exposure_C == 0 and inkv_accuracy_A == 0 and inkv_accuracy_C == 0
    $ assert lw_note_lines() == ["风里有水腥气", "脚边放着一瓶水", "话没说出来"]
    $ assert inkv_note_self == "不太行"
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    return

testcase lw_t25_act3_patrol_silent:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_patrol_silent_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没锁，只是把门掩上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（踩着石阶中间那些磨得发白的凹处往上走。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（先朝堤下街望了一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（接过水，放在脚边没喝。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    click "（没说话。）"
    pause 0.5
    screenshot "60-t25-3-05-silent"
    advance until screen "choice" timeout 120
    pause 0.2
    $ assert lw_note_lines() == ["风里有水腥气", "脚边放着一瓶水", "话没说出来"]
    $ assert inkv_exposure_B == 0 and inkv_weight_B == 0 and inkv_accuracy_B == 0
    click "（把手插进外套口袋里。）"
    advance until screen "choice" timeout 120
    pause 0.2
    click "（回头看了一眼巷口那盏路灯。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-053 第三幕 3-06《水退了》[S] 呼吸口
#   无主选项、无结算；6 处微选项零变量；此刻手记 3 组词条；note_self 四选一引用；maintenance >= 4 起身变体
# ===========================================================================
label lw_test_act3_receded_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_sank = True
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    $ persistent.lw_note_auto = False
    call expression "ink_a3_06_entry" from _lw_test_t26_06
    $ assert inkv_maintenance == 2 and inkv_exposure_B == 1 and inkv_flag_sank == True
    $ assert inkv_exposure_A == 0 and inkv_exposure_C == 0 and inkv_accuracy_A == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 0 and inkv_weight_B == 0 and inkv_weight_C == 0 and inkv_place == 0
    $ assert lw_note_lines() == ["明天中午去姐家", "滩涂露出来了", "鞋底沾了湿泥"]
    $ assert inkv_note_self == "还撑得住"
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    return

testcase lw_t26_act3_receded:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_receded_start")
    pause 1.0
    $ assert lw_note_lines() == ["天刚亮", "风扇停了一夜", "楼下有扫地的声音"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（拎起门口的垃圾袋，下楼时顺手带下去。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（在早点摊买一根油条，边走边吃。）"
    # 上堤：警戒线撤了，水尺泥线与滩涂出现
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["警戒线撤了", "水尺上有一道泥线", "滩涂露出来了"]
    click "（伸手摸了一下铁链上那个解下来的结。）"
    pause 0.3
    click "此刻"
    pause 0.4
    assert screen "lw_note_card"
    screenshot "61-t26-3-06-note-dike"
    click "合上"
    pause 0.3
    advance until screen "choice" timeout 60
    pause 0.2
    click "（用指头比了比水尺上的泥线。）"
    pause 1.2
    screenshot "62-t26-3-06-mudline"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（弯腰捡起一只螺壳。）"
    advance until screen "choice" timeout 60
    pause 0.3
    screenshot "63-t26-3-06-call"
    click "（用肩膀夹着手机，弯腰把松开的鞋带系好。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-054 第三幕 3-07《空白的表》A 线分水岭
#   t27：①「是。」（exposure_A 2→3，maintenance 2 → accuracy_A 2；三选项含高准确度变体）
#   t28：②「我不是故意的。」低暴露变体（exposure_A 1→2，accuracy_A 2；flag_faked_ticks=False 叙述）
#   t29：③「我没有。」（exposure_A 保持 2，accuracy_A 2→1；maintenance 4 变体）
# ===========================================================================
label lw_test_act3_blank_table_yes_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = True
    $ lw_note_reset()
    $ inkv_note_self = "说不清"
    $ persistent.lw_note_auto = False
    call expression "ink_a3_07_entry" from _lw_test_t27_07
    $ assert inkv_exposure_A == 3 and inkv_accuracy_A == 2 and inkv_maintenance == 2
    $ assert inkv_exposure_B == 1 and inkv_exposure_C == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_flag_faked_ticks == True and inkv_note_self == "说不清"
    $ assert lw_note_lines() == ["表还放在桌上", "姐没再问", "鱼还剩半条"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert not any(ch.isdigit() for x in (lw_note_lines() + [inkv_note_self]) for ch in x)
    return

testcase lw_t27_act3_blank_table_yes:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_blank_table_yes_start")
    pause 1.0
    $ assert lw_note_lines() == ["周六中午", "电梯里有饭味", "澜庭六号楼"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（挑了一串青提，让老板娘称了。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（换鞋的时候，抬眼看了看冰箱门。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（低头把那块没刺的鱼肉吃了。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把面前的空碗摞起来，端去厨房。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["表从冰箱上取下来了", "姐的手压在纸上", "鱼还剩半条"]
    click "（低下头，顺着格子一格一格看过去。）"
    advance until screen "choice" timeout 60
    pause 0.3
    screenshot "64-t27-3-07-choice"
    click "「是。」"
    pause 0.3
    advance
    pause 0.4
    screenshot "65-t27-3-07-yes"
    $ assert inkv_exposure_A == 3 and inkv_maintenance == 2
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert inkv_exposure_A == 3 and inkv_accuracy_A == 2 and inkv_maintenance == 2
    $ assert lw_note_lines() == ["表还放在桌上", "姐没再问", "鱼还剩半条"]
    click "（伸手接过保鲜盒。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


label lw_test_act3_blank_table_motive_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 3
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ lw_note_reset()
    $ inkv_note_self = ""
    $ persistent.lw_note_auto = False
    call expression "ink_a3_07_entry" from _lw_test_t28_07
    $ assert inkv_exposure_A == 2 and inkv_accuracy_A == 2 and inkv_maintenance == 3
    $ assert inkv_exposure_B == 1 and inkv_flag_faked_ticks == False and inkv_note_self == ""
    $ assert lw_note_lines() == ["表还放在桌上", "姐没再问", "鱼还剩半条"]
    return

testcase lw_t28_act3_blank_table_motive:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_blank_table_motive_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    click "（想起电话里那句“你别买东西”，空手上楼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（弯腰换拖鞋，把自己的鞋摆正。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把鱼肉拨到碗边，先夹了一筷子青菜。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（坐在椅子上没动。）"
    advance until screen "choice" timeout 60
    pause 0.2
    assert screen "choice"
    click "（没有看表，抬眼看姐姐的手。）"
    advance until screen "choice" timeout 60
    pause 0.3
    screenshot "66-t28-3-07-choice-motive"
    click "「我不是故意的。」"
    pause 0.3
    advance
    pause 0.4
    screenshot "67-t28-3-07-motive"
    $ assert inkv_exposure_A == 2 and inkv_accuracy_A == 2 and inkv_maintenance == 3
    advance until screen "choice" timeout 60
    pause 0.2
    click "「不用了，你们留着晚上吃。」"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


label lw_test_act3_blank_table_deny_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ inkv_maintenance = 4
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ inkv_flag_faked_ticks = False
    $ lw_note_reset()
    $ inkv_note_self = "不太行"
    $ persistent.lw_note_auto = False
    call expression "ink_a3_07_entry" from _lw_test_t29_07
    $ assert inkv_exposure_A == 2 and inkv_accuracy_A == 1 and inkv_maintenance == 4
    $ assert inkv_exposure_B == 1 and inkv_note_self == "不太行"
    $ assert lw_note_lines() == ["表还放在桌上", "姐没再问", "鱼还剩半条"]
    return

testcase lw_t29_act3_blank_table_deny:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_blank_table_deny_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    click "（挑了一串青提，让老板娘称了。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（换鞋的时候，抬眼看了看冰箱门。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（低头把那块没刺的鱼肉吃了。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把面前的空碗摞起来，端去厨房。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（低下头，顺着格子一格一格看过去。）"
    advance until screen "choice" timeout 60
    pause 0.3
    click "「我没有。」"
    pause 0.3
    advance
    pause 0.4
    screenshot "68-t29-3-07-deny"
    $ assert inkv_exposure_A == 2 and inkv_accuracy_A == 1 and inkv_maintenance == 4
    advance until screen "choice" timeout 60
    pause 0.2
    click "（伸手接过保鲜盒。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-055 音频草稿占位接入：BGM-A 草稿（bgm_l2）/ 雨天环境草稿（amb）/ 设置开关 / 离开即停
# ===========================================================================
label lw_test_audio_draft_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ persistent.lw_draft_audio = True
    $ lw_sync_scene_audio("a1_01")
    $ assert LW_AUDIO_DRAFT_AVAILABLE == True and LW_AUDIO_AVAILABLE == False
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_dike_a"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    $ lw_sync_scene_audio("a3_03")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_dike_a"]
    $ lw_sync_scene_audio("a3_07")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_sister_home"]
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_rel_b"]
    $ persistent.lw_draft_audio = False
    $ lw_apply_accessibility()
    $ assert not renpy.music.get_playing(channel="bgm_l2") and not renpy.music.get_playing(channel="amb")
    $ persistent.lw_draft_audio = True
    $ lw_apply_accessibility()
    $ lw_sync_scene_audio("a2_03")
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_dike_a"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    $ lw_set_maintenance_layer(4)
    $ lw_set_maintenance_layer(2)
    $ lw_stop_draft_audio()
    $ assert not renpy.music.get_playing(channel="bgm_l2") and not renpy.music.get_playing(channel="amb")
    $ lw_stop_all_audio()
    return

testcase lw_t30_audio_draft:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    pause 1.5
    run Start("lw_test_audio_draft_start")
    pause 1.0
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-056 Phase B AI 辅助稿（首版临时美术）接入：BG-08a 于 2-02 / 2-06；沈青立绘于 3-07
# ===========================================================================
label lw_test_phase_b_art_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a2_02")
    $ assert renpy.showing("bg_tailor_afternoon")
    "（画面测试 1：2-02 秀兰裁缝铺·内（开门）—— BG-08a）"
    $ lw_apply_scene_visual("a2_06")
    $ assert renpy.showing("bg_tailor_afternoon_july")
    "（画面测试 2：2-06 秀兰裁缝铺·七月午后—— D-099 专属背景）"
    $ lw_apply_scene_visual("a3_07")
    $ assert renpy.showing("bg_sister_home_noon") and not renpy.showing("shenqing")
    "（画面测试 3：3-07 姐姐家背景，沈青尚未出场）"
    $ lw_visual_on_label("ink_a3_07_lunch")
    $ assert renpy.showing("shenqing warm")
    "（画面测试 4：3-07 午饭，沈青·温和笑）"
    $ lw_visual_on_label("ink_a3_07_choice")
    $ assert renpy.showing("shenqing worried")
    "（画面测试 5：3-07 问表，沈青·着急）"
    $ lw_visual_on_label("ink_a3_07_departure")
    $ assert renpy.showing("shenqing warm")
    "（画面测试 6：3-07 门口，沈青·温和笑）"
    $ lw_visual_on_label("ink_a3_07_scene_end")
    $ assert not renpy.showing("shenqing")
    "（画面测试 7：3-07 结束，立绘收起）"
    $ lw_apply_scene_visual("a1_01")
    $ assert renpy.showing("bg_dike_morning")
    return

testcase lw_t31_phase_b_art:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_phase_b_art_start")
    pause 1.0
    $ assert renpy.showing("bg_tailor_afternoon")
    screenshot "69-t31-2-02-bg08"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_afternoon_july")
    advance
    pause 0.3
    $ assert renpy.showing("bg_sister_home_noon") and not renpy.showing("shenqing")
    advance
    pause 0.3
    $ assert renpy.showing("shenqing warm")
    screenshot "70-t31-3-07-shenqing-warm"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing worried")
    screenshot "71-t31-3-07-shenqing-worried"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing warm")
    advance
    pause 0.3
    $ assert not renpy.showing("shenqing")
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-059 第三幕 3-08《坐在堤上的人》（CW-02 · 默认跳过并显示摘要）
#   t32：默认设置（lw_cw02_allow_play=False）→ 提示卡只有“按设置跳过（显示摘要）”→ 摘要句 → 手记 → 零变量差异、flag_cwc02_played=False
#   t33：设置允许播放（lw_cw02_allow_play=True，weight_B=2）→ 提示卡出现“播放这段”→ 原文（许野坐下）→ 同一手记/零变量差异、flag_cwc02_played=True
# ===========================================================================
label lw_test_cw02_skip_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw02_allow_play = False
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ lw_note_reset()
    $ inkv_note_self = ""
    $ flag_cwc02_played = False
    call lw_reading_play("a3_08", "3-08 坐在堤上的人", ["01", "02"], "“撑不下去”的念头（不含任何方法或过程描写）。按你的设置，这段默认跳过并显示一句摘要。", "那一晚你在堤上坐了很久。后来有人来了。") from _lw_test_t32_cw02
    $ assert flag_cwc02_played == False
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0 and inkv_exposure_B == 0 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 0 and inkv_weight_B == 0 and inkv_weight_C == 0 and inkv_place == 0
    $ assert lw_note_lines() == ["在堤上坐了很久", "旁边有人坐下来", "没问你怎么了"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == ""
    return

testcase lw_t32_cw02_scene_skip:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_cw02_skip_start")
    pause 1.0
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.2
    assert screen "lw_scene_prompt_cw02"
    screenshot "72-t32-cw02-prompt-default"
    click "按设置跳过（显示摘要）"
    pause 1.2
    screenshot "73-t32-cw02-summary"
    advance
    pause 0.3
    advance until screen "main_menu" timeout 120


label lw_test_cw02_play_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw02_allow_play = True
    $ persistent.lw_cw02_summary = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 2
    $ inkv_weight_C = 0
    $ inkv_place = 0
    $ lw_note_reset()
    $ inkv_note_self = ""
    $ flag_cwc02_played = False
    call lw_reading_play("a3_08", "3-08 坐在堤上的人", ["01", "02"], "“撑不下去”的念头（不含任何方法或过程描写）。按你的设置，这段默认跳过并显示一句摘要。", "那一晚你在堤上坐了很久。后来有人来了。") from _lw_test_t33_cw02
    $ assert flag_cwc02_played == True
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0 and inkv_exposure_B == 1 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 0 and inkv_weight_B == 2 and inkv_weight_C == 0 and inkv_place == 0
    $ assert lw_note_lines() == ["在堤上坐了很久", "旁边有人坐下来", "没问你怎么了"]
    $ assert inkv_note_self == ""
    return

testcase lw_t33_cw02_scene_play:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_cw02_play_start")
    pause 1.0
    advance until screen "lw_scene_prompt_cw02" timeout 30
    pause 0.2
    assert screen "lw_scene_prompt_cw02"
    screenshot "74-t33-cw02-prompt-allow"
    click "播放这段"
    pause 0.4
    screenshot "75-t33-cw02-play-start"
    advance until screen "main_menu" timeout 240

# ===========================================================================
# D-062 第三幕 3-09《最低的一格》（W-2 幕末；main_line 锁定）
#   t34：④「谁也没想到。」+ w1_pick="A"（W-1 选了姐姐）→ 权重不变，main_line="A"；手记 / note_self / 微选项
#   t35：②「许野。」+ 前置 weight_A=2, weight_B=0 → weight_B=2 平局，平局取 W-2 所选线 → main_line="B"
# ===========================================================================
label lw_test_act3_lowest_notch_none_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 3
    $ inkv_weight_B = 1
    $ inkv_weight_C = 0
    $ inkv_w1_pick = "A"
    $ inkv_main_line = ""
    $ inkv_place = 0
    $ inkv_flag_sank = False
    $ lw_note_reset()
    $ inkv_note_self = "说不清"
    call expression "ink_a3_09_entry" from _lw_test_t34_09
    $ assert inkv_weight_A == 3 and inkv_weight_B == 1 and inkv_weight_C == 0
    $ assert inkv_main_line == "A" and inkv_w1_pick == "A"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 2 and inkv_exposure_B == 1 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0 and inkv_place == 0
    $ assert lw_note_lines() == ["在堤上坐到灯亮", "路过包子铺", "买了一个热的"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == "说不清"
    return

testcase lw_t34_act3_lowest_notch_none:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_lowest_notch_none_start")
    pause 1.0
    $ assert lw_note_lines() == ["周日十一点", "屋里焖着", "手机亮着没看"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（先拿起手机，把消息从上看到下。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（顺手拿抹布把台面擦了一遍。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没换，穿着旧T恤下了楼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（在石阶最上头坐下来。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["水尺露到最底下一格", "堤上有人遛狗", "手机在口袋里"]
    click "（没拿手机，手撑在膝盖上。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "76-t34-3-09-choice"
    click "谁也没想到。"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert inkv_weight_A == 3 and inkv_weight_B == 1 and inkv_weight_C == 0 and inkv_main_line == "A"
    $ assert lw_note_lines() == ["在堤上坐到灯亮", "路过包子铺", "买了一个热的"]
    screenshot "77-t34-3-09-tail"
    click "（买了一个肉包，捧在手里。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


label lw_test_act3_lowest_notch_tie_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 2
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_w1_pick = "A"
    $ inkv_main_line = ""
    $ inkv_place = 0
    $ inkv_flag_sank = False
    $ lw_note_reset()
    $ inkv_note_self = ""
    call expression "ink_a3_09_entry" from _lw_test_t35_09
    $ assert inkv_weight_A == 2 and inkv_weight_B == 2 and inkv_weight_C == 0
    $ assert inkv_main_line == "B" and inkv_w1_pick == "A"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 1 and inkv_exposure_B == 1 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0 and inkv_place == 0
    $ assert lw_note_lines() == ["在堤上坐到灯亮", "路过包子铺", "买了一个热的"]
    return

testcase lw_t35_act3_lowest_notch_tie:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act3_lowest_notch_tie_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没碰手机，先看着天花板。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把水龙头拧紧，听它还滴不滴。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（出门前换了件外套。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（先靠着铁桩站了一会儿，再坐下来。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把手机从口袋里拿出来，看一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "许野。"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert inkv_weight_A == 2 and inkv_weight_B == 2 and inkv_main_line == "B"
    click "（没买，直接从巷口拐回去。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


# D-064 第四幕 4-01《木牌》（C 线重开；main_line 变体 + place+1）
label lw_test_act4_wooden_sign_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 2
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 2
    $ inkv_weight_A = 2
    $ inkv_weight_B = 1
    $ inkv_weight_C = 3
    $ inkv_w1_pick = "C"
    $ inkv_main_line = "C"
    $ inkv_place = 1
    $ inkv_flag_sank = False
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    call expression "ink_a4_01_entry" from _lw_test_t36_04
    $ assert inkv_place == 2 and inkv_main_line == "C" and inkv_w1_pick == "C"
    $ assert inkv_weight_A == 2 and inkv_weight_B == 1 and inkv_weight_C == 3
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 1 and inkv_exposure_B == 1 and inkv_exposure_C == 2
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 0 and inkv_accuracy_C == 2
    $ assert inkv_flag_sank == False
    $ assert lw_note_lines() == ["十一点半", "指甲缝里有灰", "木牌还在门后"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == "还撑得住"
    return


testcase lw_t36_act4_wooden_sign:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_act4_wooden_sign_start")
    pause 1.0
    $ assert lw_note_lines() == ["九月初 周二", "盐罐子空了", "窗帘只拉开一半"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（蹲下去把鞋带系紧。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（停下脚步，蹲下来看了它一会儿。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["太阳不烫了", "巷子里有风", "盐还没买"]
    click "（在早点摊前停了一下，买了杯豆浆。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（弯腰之前，先把靠在墙根的木牌扶正。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["屋里一股旧布味", "缝纫机没盖布", "热水瓶搁在脚边"]
    click "（端起杯子，一口一口喝完了。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["一筐扣子", "分深色和浅色", "拿不准的放边上"]
    click "（挑了个靠门的小板凳坐下，离门口近一点。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "78-t36-4-01-choice"
    click "（把竹筐往自己这边挪了挪。）「那我留下来，把这筐分完。」"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120


# ===========================================================================
# D-066 全素材二次接入：BG-08a 扩用（1-05 / 2-09 w_c / 4-01 inside）、
#   沈青立绘扩用（1-06 / 2-05 / 2-08 / 2-09 w_a）、视频 NA-81（3-01 levee_morning）、
#   雨声草稿扩用（3-01 rain_and_umbrella 中途起雨）
# ===========================================================================
label lw_test_asset_full_start:
    $ lw_apply_accessibility()
    # D-080：33 个试读场景 + 1-03 示例 + CW-02 演示全部有背景（不再是 bg paper 纯暗底）；逐场景断言可显示
    $ _lw_cover = [x["key"] for x in LW_READING_SCENES]
    $ assert len(_lw_cover) == 33, "试读场景数应为 33"
    $ assert all(k in LW_VISUAL_BG and LW_VISUAL_BG[k] != "bg paper" for k in _lw_cover), "有场景缺背景映射"
    $ _lw_cover_ok = []
    $ [(_lw_cover_ok.append(bool(renpy.showing(LW_VISUAL_BG[k]))) if lw_apply_scene_visual(k) is None else None) for k in _lw_cover]
    $ assert all(_lw_cover_ok) and len(_lw_cover_ok) == 33, "有场景背景未显示"
    $ assert LW_VISUAL_BG.get("s_1_03") == "bg_room_night" and LW_VISUAL_BG.get("s_cw02") == "bg_dike_night"
    $ assert len(set(LW_VISUAL_BG[k] for k in _lw_cover)) >= 22, "背景复用过多"
    $ lw_apply_scene_visual("a1_05")
    $ assert renpy.showing("bg_tailor_morning")
    "（素材接入测试 1：1-05 下周三·裁缝铺内·上午 BG-08f）"
    $ lw_apply_scene_visual("a3_01")
    $ assert renpy.showing("bg_gauge_morning")
    $ lw_sync_scene_audio("a3_01")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_flood_river"]
    $ lw_audio_on_label("ink_a3_01_rain_and_umbrella")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    $ lw_sync_scene_audio("a3_02")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_room_day"]
    $ lw_visual_on_label("ink_a3_01_levee_morning")
    $ assert renpy.showing("bg_gauge_morning")
    "（素材接入测试 2：3-01 涨水·堤上晨 视频草稿循环）"
    $ lw_visual_on_label("ink_a3_01_library_arrive")
    $ assert renpy.showing("bg_library_flood") and renpy.showing("laowu calm")
    $ lw_visual_on_label("ink_a3_01_moving_books")
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu calm")
    $ lw_visual_on_label("ink_a3_01_noon_street")
    $ assert renpy.showing("bg_street_flood") and renpy.showing("linxiulan calm")
    $ lw_visual_on_label("ink_a3_01_xuye_arrives")
    $ assert renpy.showing("bg_library_flood") and renpy.showing("xuye calm") and not renpy.showing("laowu")
    $ lw_apply_scene_visual("a4_01")
    $ assert renpy.showing("bg_room_morning")
    $ lw_visual_on_label("ink_a4_01_alley")
    $ assert renpy.showing("bg_street_day")
    $ lw_visual_on_label("ink_a4_01_shop_door")
    $ assert renpy.showing("bg_tailor_outside")
    $ lw_visual_on_label("ink_a4_01_inside")
    $ assert renpy.showing("bg_tailor_halfopen")
    "（素材接入测试 3：4-01 木牌·进店后 BG-08a）"
    $ lw_apply_scene_visual("a1_06")
    $ assert renpy.showing("bg_sister_sunday") and not renpy.showing("shenqing")
    $ lw_visual_on_label("ink_a1_06_schedule_appears")
    $ assert renpy.showing("shenqing warm")
    "（素材接入测试 4：1-06 周日的饭·沈青立绘）"
    $ lw_visual_on_label("ink_a1_06_a1_no")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_label("ink_a1_06_after_lunch")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a1_06_scene_end")
    $ assert not renpy.showing("shenqing")
    $ lw_apply_scene_visual("a2_05")
    $ assert renpy.showing("bg_sister_feast")
    $ lw_visual_on_label("ink_a2_05_scene_start")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a2_05_b_no_unheard")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_label("ink_a2_05_tail")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a2_05_scene_end")
    $ assert not renpy.showing("shenqing")
    $ lw_apply_scene_visual("a2_08")
    $ assert renpy.showing("bg_room_morning_july")
    $ lw_visual_on_label("ink_a2_08_saw_table")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_label("ink_a2_08_scene_end")
    $ assert not renpy.showing("shenqing")
    $ lw_apply_scene_visual("a2_09")
    $ assert renpy.showing("bg_room_night_summer")
    $ lw_visual_on_label("ink_a2_09_w_a")
    $ assert renpy.showing("shenqing warm") and renpy.showing("bg_sister_home_summer")
    $ lw_visual_on_label("ink_a2_09_tail")
    $ assert not renpy.showing("shenqing") and renpy.showing("bg_dike_summer_evening")
    $ lw_visual_on_label("ink_a2_09_w_b")
    $ assert renpy.showing("bg_mudflat_day")
    $ lw_visual_on_label("ink_a2_09_w_c")
    $ assert renpy.showing("bg_tailor_summer")
    $ lw_visual_on_label("ink_a2_09_tail")
    $ assert renpy.showing("bg_dike_summer_evening")
    $ lw_apply_scene_visual("a2_04")
    $ lw_visual_on_label("ink_a2_04_b_out")
    $ assert renpy.showing("bg_mudflat_night")
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_label("ink_a3_03_b_leave")
    $ assert renpy.showing("bg_dike_night")
    $ lw_visual_on_label("ink_a3_03_tail_talk")
    $ assert renpy.showing("bg_room_morning")
    $ lw_apply_scene_visual("a4_05")
    $ assert renpy.showing("bg_alley_autumn")
    $ lw_visual_on_label("ink_a4_05_scene_end")
    $ assert renpy.showing("bg_alley_autumn")
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_msg")
    $ assert renpy.showing("bg_door7_night") and renpy.showing("xuye tired")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye calm")
    $ lw_apply_scene_visual("s_1_03")
    $ assert renpy.showing("bg_room_night")
    $ lw_apply_scene_visual("s_cw02")
    $ assert renpy.showing("bg_dike_night")
    $ lw_apply_scene_visual("a3_07")
    $ assert renpy.showing("bg_sister_home_noon")
    $ lw_stop_all_audio()
    return

testcase lw_t37_asset_full:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    pause 1.5
    run Start("lw_test_asset_full_start")
    pause 1.0
    $ assert renpy.showing("bg_tailor_morning")
    screenshot "79-t37-1-05-bg08"
    advance
    pause 0.3
    $ assert renpy.showing("bg_gauge_morning")
    pause 1.0
    screenshot "80-t37-3-01-video-gauge"
    advance
    pause 0.9
    $ assert renpy.showing("bg_tailor_halfopen")
    screenshot "81-t37-4-01-inside-bg08"
    advance
    pause 0.9
    $ assert renpy.showing("shenqing warm")
    screenshot "82-t37-1-06-shenqing"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-067 第四幕 4-02《十点前》：B 线完整展开（3 主选项，① → place+1；6 微选项 + 手记 3 组）
# ===========================================================================
label lw_test_ten_before_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 2
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 2
    $ inkv_weight_B = 3
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "B"
    $ inkv_main_line = "B"
    $ inkv_place = 1
    $ inkv_flag_sank = False
    $ inkv_flag_b2_pact = False
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    call expression "ink_a4_02_entry" from _lw_test_t38_04
    $ assert inkv_place == 2 and inkv_main_line == "B" and inkv_w1_pick == "B"
    $ assert inkv_flag_b2_pact == True
    $ assert inkv_weight_A == 2 and inkv_weight_B == 3 and inkv_weight_C == 1
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 1 and inkv_exposure_B == 2 and inkv_exposure_C == 1
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 1 and inkv_accuracy_C == 1
    $ assert inkv_flag_sank == False
    $ assert lw_note_lines() == ["快十点了", "桌上只剩两只空瓶", "7 号楼那盏灯还亮着"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == "还撑得住"
    return

testcase lw_t38_act4_ten_before:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_ten_before_start")
    pause 1.0
    $ assert lw_note_lines() == ["九月初 周四", "屋里闷了一天", "手机搁在桌上"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（往那只旅行包看了一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（接过来，先喝了一口。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["巷口炒粉摊", "铁锅烧得旺", "老王叫许野“小许”"]
    click "（接过筷子，先吃了一口。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把筷子放下，看着他。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（放下筷子，把两只手搁在桌沿上。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "83-t38-4-02-choice"
    click "「每天十点前发个‘在’字。我去不了也说一声。」"
    advance until screen "choice" timeout 60
    pause 0.5
    click "（在门口停下来，抬手摸了摸六点的脑袋。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-067 第四幕 4-02《十点前》：非 B 线（main_line == "A"）简略背景场景（无主选项、零变量、2 微选项）
# ===========================================================================
label lw_test_ten_before_other_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 3
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 0
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 1
    $ inkv_flag_sank = True
    $ inkv_flag_b2_pact = False
    $ lw_note_reset()
    $ inkv_note_self = ""
    call expression "ink_a4_02_entry" from _lw_test_t39_04
    $ assert inkv_place == 1 and inkv_main_line == "A" and inkv_w1_pick == "A"
    $ assert inkv_flag_b2_pact == False
    $ assert inkv_weight_A == 4 and inkv_weight_B == 1 and inkv_weight_C == 0
    $ assert inkv_maintenance == 3 and inkv_exposure_A == 1 and inkv_exposure_B == 1 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 0 and inkv_accuracy_C == 1
    $ assert inkv_flag_sank == True
    $ assert lw_note_lines() == ["回到屋里", "手机停在聊天界面", "窗外路灯照着桌角"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    return

testcase lw_t39_act4_ten_before_other:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_ten_before_other_start")
    pause 1.0
    $ assert lw_note_lines() == ["九月初 周四", "屋里闷了一天", "手机搁在桌上"]
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["九月初 周四", "下楼扔垃圾", "7 号楼门口亮着灯"]
    click "（问了一句：「怎么突然就定了？」）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "84-t39-4-02-other"
    click "（把垃圾袋扔进垃圾桶，回了他一句「哦」。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-068 第四幕 4-03《一床被单》：A 线完整展开（3 主选项，① → exposure_A+1；6 微选项 + 手记 3 组；沈青立绘）
# ===========================================================================
label lw_test_one_sheet_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 0
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 1
    $ inkv_flag_sank = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a3_open = False
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    call expression "ink_a4_03_entry" from _lw_test_t40_04
    $ assert inkv_flag_a3_open == True
    $ assert inkv_exposure_A == 2 and inkv_maintenance == 2 and inkv_place == 1
    $ assert inkv_main_line == "A" and inkv_w1_pick == "A"
    $ assert inkv_exposure_B == 1 and inkv_exposure_C == 0 and inkv_accuracy_A == 2 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 4 and inkv_weight_B == 1 and inkv_weight_C == 0
    $ assert inkv_flag_sank == False and inkv_flag_a1_hesitated == False and inkv_flag_cwc02_played == False
    $ assert lw_note_lines() == ["被单有太阳味", "手机亮了一下", "冰箱上磁铁还在"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == "还撑得住"
    return

testcase lw_t40_act4_one_sheet:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_one_sheet_start")
    pause 1.0
    $ assert lw_note_lines() == ["九月初 周六", "太阳晒到窗台", "冰箱门上空了一块"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（弯腰把床上的薄毯叠起来。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["门外站着姐", "抱着一床被单", "她没有掏钥匙"]
    click "（走过去，把眼睛凑到猫眼上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（手停在门把上，没有动。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    pause 0.2
    $ assert not renpy.showing("shenqing")
    screenshot "85-t40-4-03-choice"
    click "（把门打开。）「姐，进来坐会儿吧。不过今天别收我屋子。」"
    pause 0.3
    $ assert renpy.showing("shenqing")
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert inkv_exposure_A == 2 and inkv_maintenance == 2
    $ assert lw_note_lines() == ["被单有太阳味", "手机亮了一下", "冰箱上磁铁还在"]
    $ assert not renpy.showing("shenqing")
    click "（站到床边，把被单抖开。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（回了一个“嗯”。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（倒了点水在袖口上，把那块空出来的地方擦了擦。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-068 第四幕 4-03《一床被单》：非 A 线（main_line == "B"）简略背景场景（无主选项、零变量、3 微选项）
# ===========================================================================
label lw_test_one_sheet_other_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_03")
    scene bg paper
    $ persistent.lw_draft_audio = False
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 3
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 2
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 0
    $ inkv_w1_pick = "B"
    $ inkv_main_line = "B"
    $ inkv_place = 1
    $ inkv_flag_sank = True
    $ inkv_flag_a3_open = False
    $ lw_note_reset()
    $ inkv_note_self = ""
    call expression "ink_a4_03_entry" from _lw_test_t41_04
    $ assert inkv_flag_a3_open == False
    $ assert inkv_maintenance == 3 and inkv_exposure_A == 1 and inkv_exposure_B == 2 and inkv_exposure_C == 0
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 4 and inkv_weight_B == 1 and inkv_weight_C == 0
    $ assert inkv_main_line == "B" and inkv_w1_pick == "B" and inkv_place == 1
    $ assert inkv_flag_sank == True
    $ assert lw_note_lines() == ["被单抱在手里", "屋里一股太阳味", "手机没有再响"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    return

testcase lw_t41_act4_one_sheet_other:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_one_sheet_other_start")
    pause 1.0
    $ assert lw_note_lines() == ["九月初 周六", "太阳晒到窗台", "冰箱门上空了一块"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（弯腰把床上的薄毯叠起来。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["姐站在门外", "被单晒得发脆", "她说“搁下就走”"]
    $ assert renpy.showing("shenqing")
    assert screen "choice"
    screenshot "86-t41-4-03-other"
    click "（伸手接过袋子，说了声“谢谢姐”。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert not renpy.showing("shenqing")
    click "（把被单从袋子里拿出来，抖开看了看。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-069 第四幕 4-04《工作台》（C-3 主选择：① 需 place >= 1 或 exposure_C >= 2，否则收缩；
#   ① → flag_c3_took=true、place+1（clamp 2）；② / ③ 无变化；林秀兰立绘 + 工作台微动背景 + 语音草稿）
# ===========================================================================
label lw_test_workbench_take_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_04")
    $ persistent.lw_draft_audio = False
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 2
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 2
    $ inkv_weight_A = 2
    $ inkv_weight_B = 1
    $ inkv_weight_C = 3
    $ inkv_w1_pick = "C"
    $ inkv_main_line = "C"
    $ inkv_place = 1
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    call expression "ink_a4_04_entry" from _lw_test_t42_04
    $ assert inkv_flag_c3_took == True and inkv_place == 2 and inkv_main_line == "C" and inkv_w1_pick == "C"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 1 and inkv_exposure_B == 1 and inkv_exposure_C == 2
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 0 and inkv_accuracy_C == 2
    $ assert inkv_weight_A == 2 and inkv_weight_B == 1 and inkv_weight_C == 3
    $ assert inkv_flag_sank == False and inkv_flag_faked_ticks == False and inkv_flag_cwc02_played == False and inkv_flag_a1_hesitated == False
    $ assert lw_note_lines() == ["四点半 天阴着", "缝纫机蒙了蓝布", "巷口桂花香"]
    $ assert len(lw_note_lines()) <= 5 and all(len(x) <= 12 for x in lw_note_lines())
    $ assert inkv_note_self == "还撑得住"
    $ assert renpy.showing("bg_tailor_workbench") and not renpy.showing("linxiulan")
    return


testcase lw_t42_act4_workbench_take:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_workbench_take_start")
    pause 1.0
    $ assert renpy.showing("bg_tailor_workbench") and not renpy.showing("linxiulan")
    $ assert lw_note_lines() == ["九月中 周二下午", "林师傅发来一条消息", "巷口桂花开了"]
    advance until screen "choice" timeout 60
    pause 0.2
    click "（出门前，把上回没分完的那半袋扣子拎上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["铺子门口堆着纸箱", "隔壁停着一辆小货车", "卷帘门全拉开了"]
    click "（在台阶底下站住，先看了一眼那堆纸箱。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["布架空了一半", "纸箱里码着旧报纸", "缝纫机还在原位"]
    $ assert renpy.showing("linxiulan calm")
    click "（起身过去，帮她把那只纸箱扶正。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["她说月底交钥匙", "最里头那张长台子", "她问你接不接"]
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan worried")
    screenshot "87-t42-4-04-choice"
    click "「我想接。一周来三天行吗？」"
    pause 0.4
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_take.mp3"
    $ assert renpy.showing("linxiulan soft")
    screenshot "88-t42-4-04-take"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["台子给你留三个月", "周一、周三、周五", "手里多了一把钥匙"]
    click "（伸手摸了一下台面那道划痕。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["四点半 天阴着", "缝纫机蒙了蓝布", "巷口桂花香"]
    $ assert not renpy.showing("linxiulan")
    click "（在台阶底下站了一会儿，回头往铺子里看了一眼。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（回了一个「好」。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_voice = True


label lw_test_workbench_gate_fail_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_04")
    $ persistent.lw_draft_audio = False
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_w1_pick = ""
    $ inkv_main_line = "C"
    $ inkv_place = 0
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "不太行"
    call expression "ink_a4_04_entry" from _lw_test_t43_04
    $ assert inkv_flag_c3_took == False and inkv_place == 0 and inkv_main_line == "C"
    $ assert inkv_maintenance == 2 and inkv_exposure_C == 1 and inkv_exposure_A == 0 and inkv_exposure_B == 0
    $ assert inkv_accuracy_A == 0 and inkv_accuracy_B == 0 and inkv_accuracy_C == 0
    $ assert inkv_weight_A == 0 and inkv_weight_B == 0 and inkv_weight_C == 0
    $ assert lw_note_lines() == ["四点半 天阴着", "缝纫机蒙了蓝布", "巷口桂花香"]
    $ assert inkv_note_self == "不太行"
    $ assert renpy.showing("bg_tailor_workbench") and not renpy.showing("linxiulan")
    return


testcase lw_t43_act4_workbench_gate_fail:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_workbench_gate_fail_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    click "（只拿了钥匙和手机，空着手出门。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没停，直接走了进去。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（坐在竹凳上，打量那台蒙了布的缝纫机。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan worried")
    screenshot "89-t43-4-04-gate-fail"
    click "「我想想。」"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_think.mp3"
    click "（帮她把桌上的划粉一块一块收进铁盒。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（没有回头，顺着堤下街往巷口走。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（看着屏幕，等走到巷口才回。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_voice = True


label lw_test_workbench_other_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_04")
    $ persistent.lw_draft_audio = False
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 4
    $ inkv_exposure_A = 2
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 2
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 0
    $ inkv_weight_C = 2
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 2
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "说不清"
    call expression "ink_a4_04_entry" from _lw_test_t44_04
    $ assert inkv_flag_c3_took == False and inkv_place == 2 and inkv_main_line == "A" and inkv_w1_pick == "A"
    $ assert inkv_maintenance == 4 and inkv_exposure_A == 2 and inkv_exposure_B == 0 and inkv_exposure_C == 2
    $ assert inkv_accuracy_A == 2 and inkv_accuracy_B == 0 and inkv_accuracy_C == 1
    $ assert inkv_weight_A == 4 and inkv_weight_B == 0 and inkv_weight_C == 2
    $ assert lw_note_lines() == ["热水瓶还是温的", "最里头那张长台子", "手机在口袋里震了一下"]
    $ assert inkv_note_self == "说不清"
    $ assert renpy.showing("bg_tailor_workbench") and not renpy.showing("linxiulan")
    return


testcase lw_t44_act4_workbench_other:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_workbench_other_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["九月中 周二下午", "林师傅发来一条消息", "巷口桂花开了"]
    click "（只拿了钥匙和手机，空着手出门。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["铺子门口堆着纸箱", "隔壁停着一辆小货车", "卷帘门全拉开了"]
    click "（没停，直接走了进去。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["铺子门口堆着纸箱", "林师傅在捆旧报纸", "她说月底交钥匙"]
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan calm")
    screenshot "90-t44-4-04-other"
    click "（没问什么，帮她把脚边的纸箱扶正。）"
    advance until screen "choice" timeout 60
    pause 0.2
    $ assert lw_note_lines() == ["热水瓶还是温的", "最里头那张长台子", "手机在口袋里震了一下"]
    click "（两只手捧着杯子暖手。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-069 素材扩充包自检：新背景 / 微动循环 / 林秀兰与许野立绘 / BGM-B / 环境循环 / 音效 / 语音开关
# ===========================================================================
label lw_test_asset_expand_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # 文件均可加载
    $ assert renpy.loadable("images/bg/bg_01_dike_morning.png") and renpy.loadable("video/bg01_dike_morning_loop.webm")
    $ assert renpy.loadable("images/bg/bg_01_dike_dusk.png") and renpy.loadable("video/bg01_dike_dusk_loop.webm")
    $ assert renpy.loadable("images/bg/bg_04_room_night.png")
    $ assert renpy.loadable("images/bg/bg_05_alley_night.png") and renpy.loadable("video/bg05_alley_night_loop.webm")
    $ assert renpy.loadable("images/bg/bg_07_street_rain.png") and renpy.loadable("video/bg07_street_rain_loop.webm")
    $ assert renpy.loadable("images/bg/bg_08_tailor_closed.png") and renpy.loadable("video/bg08_tailor_closed_loop.webm")
    $ assert renpy.loadable("images/bg/bg_08_tailor_workbench.png") and renpy.loadable("video/bg08_workbench_loop.webm")
    $ assert renpy.loadable("images/chars/ch_linxiulan_calm.png") and renpy.loadable("images/chars/ch_xuye_calm.png")
    $ assert renpy.loadable("audio/drafts/bgm_rel_b_draft.mp3") and renpy.loadable("audio/drafts/amb_tailor_draft.mp3")
    $ assert renpy.loadable("audio/drafts/amb_alley_night_draft.mp3") and renpy.loadable("audio/drafts/amb_dike_wind_draft.mp3")
    $ assert renpy.loadable("audio/drafts/amb_night_low_draft.mp3")
    $ assert renpy.loadable("audio/drafts/sfx_sewing_draft.mp3") and renpy.loadable("audio/drafts/sfx_buttons_draft.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a404_offer.mp3") and renpy.loadable("audio/voice/v_lin_a404_take.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a404_think.mp3") and renpy.loadable("audio/voice/v_lin_a404_decline.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a304_open.mp3") and renpy.loadable("audio/voice/v_xu_a402_rule.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a206_pass.mp3")
    # —— D-081 素材补齐包（6 立绘 + 9 微动 + 30 音频）——
    $ assert all(renpy.loadable("images/chars/ch_" + n + ".png") for n in ("linxiulan_soft", "linxiulan_stern", "shenqing_firm", "laowu_calm", "xuye_soft", "xuye_tired"))
    $ assert all(renpy.loadable("video/" + n + "_loop.webm") for n in ("bg04_room_night", "bg05c_alley_dusk", "bg06_door7_night", "bg07d_street_flood", "bg08d_tailor_outside", "bg11e_mudflat_day"))
    $ assert all(renpy.loadable("audio/drafts/" + n + "_draft.mp3") for n in ("amb_library", "amb_room_day", "amb_sister_home", "amb_alley_day", "amb_flood_river", "amb_mudflat", "sfx_pencil", "sfx_book_page", "sfx_phone_buzz", "sfx_chopsticks", "sfx_knock", "sfx_scissors", "sfx_wood_sign", "sfx_sewing_stop", "sfx_bus_stop", "sfx_water_lap"))
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in ("v_wu_a102_care", "v_lin_a105_color", "v_lin_a202_door", "v_lin_a206_pass", "v_lin_a308_sit", "v_shen_a106_month", "v_shen_a205_ticks", "v_shen_a307_afraid", "v_shen_a308_ask", "v_xu_a104_name", "v_xu_a207_teacher", "v_xu_a303_curtain", "v_xu_a305_lamp", "v_xu_a308_sit"))
    $ assert all(k in LW_AUDIO_AMBIENCE_SCENES for k in LW_VISUAL_BG)
    $ assert all(renpy.loadable(n) for n in LW_AUDIO_DRAFT_FILES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_CUES.values())

    # 画面映射
    $ lw_apply_scene_visual("a1_01")
    $ assert renpy.showing("bg_dike_morning")
    $ lw_apply_scene_visual("a2_03")
    $ assert renpy.showing("bg_street_rain")
    $ lw_apply_scene_visual("a2_01")
    $ assert renpy.showing("bg_room_night_table")
    $ lw_apply_scene_visual("a3_04")
    $ assert renpy.showing("bg_tailor_closed_autumn") and not renpy.showing("linxiulan")
    $ lw_visual_on_label("ink_a3_04_c_knock_2")
    $ assert renpy.showing("linxiulan calm")
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_label("ink_a1_05_scene_start")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_label("ink_a1_05_scene_end")
    $ assert not renpy.showing("linxiulan")
    $ lw_apply_scene_visual("a3_09")
    $ assert renpy.showing("bg_room_august")
    $ lw_visual_on_label("ink_a3_09_dike")
    $ assert renpy.showing("bg_dike_dusk")
    $ lw_apply_scene_visual("a4_04")
    $ assert renpy.showing("bg_tailor_workbench") and not renpy.showing("linxiulan")
    $ lw_visual_on_label("ink_a4_04_arrive")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_label("ink_a4_04_offer")
    $ assert renpy.showing("linxiulan stern")
    $ lw_visual_on_label("ink_a4_04_c_take")
    $ assert renpy.showing("linxiulan soft")
    $ lw_visual_on_label("ink_a4_04_c_decline")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_label("ink_a4_04_tail")
    $ assert not renpy.showing("linxiulan")

    # 音频映射：BGM-B / 环境 / 语音与开关 / 音效
    $ lw_sync_scene_audio("a4_04")
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_rel_b"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ lw_sync_scene_audio("a1_01")
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_dike_a"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    $ lw_sync_scene_audio("a2_07")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    $ lw_sync_scene_audio("a2_01")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    $ lw_sync_scene_audio("a2_03")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    $ lw_sync_scene_audio("a4_04")
    $ lw_audio_on_label("ink_a4_04_c_take")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_take.mp3", renpy.music.get_playing(channel="voice_ai")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_buttons"]
    $ persistent.lw_draft_voice = False
    $ lw_apply_accessibility()
    $ assert not renpy.music.get_playing(channel="voice_ai")
    $ lw_audio_on_label("ink_a4_04_c_take")
    $ assert not renpy.music.get_playing(channel="voice_ai")
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()
    $ lw_voice_on_text("「好什么好。」林秀兰笑了一声，眼角的皱纹挤在一起，「就那么过。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a206_pass.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_audio_on_label("ink_a3_04_c_knock_2")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_open.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_rule.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_audio_on_label("ink_a4_04_offer")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_offer.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_audio_on_label("ink_a4_04_c_take")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_take.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_audio_on_label("ink_a4_04_c_think")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_think.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_audio_on_label("ink_a4_04_c_decline")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_decline.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # D-071 4-05 新增：公交站小雨背景 / 微动循环 / 3 条核心语音 / 雨伞音效
    $ assert renpy.loadable("images/bg/bg_10_bus_stop_rain.png")
    $ assert renpy.loadable("video/bg10_bus_stop_rain_loop.webm")
    $ assert renpy.loadable("audio/voice/v_shen_a405_catch.mp3")
    $ assert renpy.loadable("audio/voice/v_xu_a405_catch.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a405_catch.mp3")
    $ assert renpy.loadable("audio/drafts/sfx_rain_umbrella_draft.mp3")

    # 截图：洪闸巷夜微动背景 + 许野立绘
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    $ lw_sync_scene_audio("a4_02")
    "（素材接入自检：洪闸巷夜微动循环 + 许野立绘）"
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye calm")
    $ lw_stop_all_audio()
    return


testcase lw_t45_asset_expand:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_asset_expand_start")
    pause 1.0
    screenshot "91-t45-assets-xuye"
    $ assert renpy.showing("bg_alley_stall_night"), "bg_alley_stall_night not showing"
    $ assert renpy.showing("xuye calm"), "xuye calm not showing"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True

# ===========================================================================
# D-071 第四幕 4-05《接住 / 没有发生》：E-0 触发点（A/B/C 接住版 + X 版）
#   t46 A 接住（沈青·公交站小雨 / 语音 / 环境雨声）
#   t47 B 接住（许野·洪闸巷夜）
#   t48 C 接住（林秀兰·裁缝铺工作台）
#   t49 A-X（maintenance=4：门槛失败收缩为 X，无核心台词、无 E-0）
#   t50 4-05 素材与音频自检（新背景/微动循环/3 条语音/雨伞音效/环境分流/开关）
#   t51 v1.19 UI/UX 纸面菜单行查（主菜单 / 读取存档 / 偏好设置 / 确认框）
# ===========================================================================
label lw_test_catch_a_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_05")
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 3
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 2
    $ inkv_flag_a3_open = True
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    $ lw_sync_scene_audio("a4_05")
    call expression "ink_a4_05_entry" from _lw_test_t46_05
    $ assert inkv_e0_tail == "A" and inkv_flag_e0_happened == True
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 3 and inkv_exposure_B == 1 and inkv_exposure_C == 1
    $ assert inkv_accuracy_A == 2 and inkv_accuracy_B == 1 and inkv_accuracy_C == 1
    $ assert inkv_weight_A == 4 and inkv_weight_B == 1 and inkv_weight_C == 1
    $ assert inkv_main_line == "A" and inkv_w1_pick == "A" and inkv_place == 2
    $ assert inkv_flag_a3_open == True and inkv_flag_b2_pact == False and inkv_flag_c3_took == False
    $ assert not renpy.showing("shenqing") and not renpy.showing("xuye") and not renpy.showing("linxiulan")
    $ assert lw_note_lines() == ["巷口 蓝伞还撑着", "三楼灯亮了", "她站了一会儿才走"]
    return


testcase lw_t46_act4_catch_a:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_catch_a_start")
    pause 1.0
    $ assert renpy.showing("bg_alley_autumn")
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["傍晚 下起小雨", "医院门口没上去", "3 路站牌下没带伞"]
    $ assert renpy.showing("bg_bus_stop_rain") and renpy.showing("shenqing warm")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    screenshot "92-t46-4-05-a-start"
    click "（往站牌里侧缩了缩，看雨落在地上。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert renpy.showing("shenqing warm") and renpy.showing("bg_bus_stop_rain")
    screenshot "92b-t46-4-05-a-micro2"
    click "（把脚边那只纸袋往自己这边挪了挪，空出半步站位。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert renpy.showing("shenqing warm") and renpy.showing("bg_bus_stop_rain")
    assert screen "choice"
    screenshot "92c-t46-4-05-a-catch-choice"
    click "「嗯。」"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert renpy.showing("shenqing warm") and renpy.showing("bg_bus_stop_rain")
    screenshot "93-t46-4-05-a-bus"
    click "（把额头靠在车窗上，闭了一会儿眼睛。）"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["巷口 蓝伞还撑着", "三楼灯亮了", "她站了一会儿才走"]
    $ assert renpy.showing("bg_room_night") and not renpy.showing("shenqing")
    screenshot "94-t46-4-05-a-tail"
    click "（把帆布包挂在门后，去烧了一壶水。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_catch_b_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_05")
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 3
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 2
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 1
    $ inkv_weight_B = 4
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "B"
    $ inkv_main_line = "B"
    $ inkv_place = 1
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = True
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    $ lw_sync_scene_audio("a4_05")
    call expression "ink_a4_05_entry" from _lw_test_t47_05
    $ assert inkv_e0_tail == "B" and inkv_flag_e0_happened == True
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 1 and inkv_exposure_B == 3 and inkv_exposure_C == 1
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 2 and inkv_accuracy_C == 1
    $ assert inkv_weight_A == 1 and inkv_weight_B == 4 and inkv_weight_C == 1
    $ assert inkv_main_line == "B" and inkv_w1_pick == "B" and inkv_place == 1
    $ assert inkv_flag_a3_open == False and inkv_flag_b2_pact == True and inkv_flag_c3_took == False
    $ assert lw_note_lines() == ["炒粉端上来 烫嘴", "煎蛋煎得有点老", "十点差五分 手机亮了一下"]
    return


testcase lw_t47_act4_catch_b:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_catch_b_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["九月底 晚上九点多", "姐来了一趟又走了", "炒粉摊的热气扑脸"]
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye soft")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    click "（拿筷子拨了拨桌上的醋瓶。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "95-t47-4-05-b-choice"
    $ assert renpy.showing("xuye soft")
    click "（接过筷子，在碗沿上磕了磕。）"
    advance until screen "choice" timeout 60
    pause 0.3
    screenshot "95b-t47-4-05-b-response"
    click "「谢谢。」"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["炒粉端上来 烫嘴", "煎蛋煎得有点老", "十点差五分 手机亮了一下"]
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye soft")
    screenshot "96-t47-4-05-b-tail"
    click "（把碗往自己这边拉了拉，没接话。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把碗里最后那口粉吃完了。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_catch_c_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_05")
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 1
    $ inkv_exposure_A = 1
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 3
    $ inkv_accuracy_A = 1
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 2
    $ inkv_weight_A = 1
    $ inkv_weight_B = 1
    $ inkv_weight_C = 4
    $ inkv_w1_pick = "C"
    $ inkv_main_line = "C"
    $ inkv_place = 2
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = True
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ lw_note_reset()
    $ inkv_note_self = "还撑得住"
    $ lw_sync_scene_audio("a4_05")
    call expression "ink_a4_05_entry" from _lw_test_t48_05
    $ assert inkv_e0_tail == "C" and inkv_flag_e0_happened == True
    $ assert inkv_maintenance == 1 and inkv_exposure_A == 1 and inkv_exposure_B == 1 and inkv_exposure_C == 3
    $ assert inkv_accuracy_A == 1 and inkv_accuracy_B == 1 and inkv_accuracy_C == 2
    $ assert inkv_weight_A == 1 and inkv_weight_B == 1 and inkv_weight_C == 4
    $ assert inkv_main_line == "C" and inkv_w1_pick == "C" and inkv_place == 2
    $ assert inkv_flag_a3_open == False and inkv_flag_b2_pact == False and inkv_flag_c3_took == True
    $ assert lw_note_lines() == ["下午四点 分完两盒扣子", "中午吃了雪菜稀饭", "手里有十一块钱"]
    return


testcase lw_t48_act4_catch_c:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_catch_c_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["九月底 周一早上", "铺子里一股旧布味", "后门钥匙在兜里"]
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan calm")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    click "（在门口站了一会儿，才抬手推门。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（低下头，把第一颗扣子捏起来。）"
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    screenshot "97-t48-4-05-c-choice"
    # D-082：4-05 C 支「你不用好起来，我才能叫你。你不好，也可以来。」新增文本 cue → 林秀兰由 calm 转 soft
    $ assert renpy.showing("linxiulan soft") and renpy.showing("bg_tailor_workbench")
    click "「嗯。」"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["下午四点 分完两盒扣子", "中午吃了雪菜稀饭", "手里有十一块钱"]
    $ assert renpy.showing("linxiulan soft")
    screenshot "98-t48-4-05-c-tail"
    click "（端着碗，坐到门槛边上去吃。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把围裙叠好，挂回门后的钉子上。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_catch_ax_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_05")
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 4
    $ inkv_exposure_A = 3
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 1
    $ inkv_flag_a3_open = True
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = True
    $ inkv_e0_tail = "旧值"
    $ lw_note_reset()
    $ inkv_note_self = "不太行"
    $ lw_sync_scene_audio("a4_05")
    call expression "ink_a4_05_entry" from _lw_test_t49_05
    $ assert inkv_e0_tail == "X" and inkv_flag_e0_happened == False
    $ assert inkv_maintenance == 4 and inkv_exposure_A == 3 and inkv_exposure_B == 1 and inkv_exposure_C == 1
    $ assert inkv_accuracy_A == 2 and inkv_accuracy_B == 1 and inkv_accuracy_C == 1
    $ assert inkv_weight_A == 4 and inkv_weight_B == 1 and inkv_weight_C == 1
    $ assert inkv_main_line == "A" and inkv_w1_pick == "A" and inkv_place == 1
    $ assert lw_note_lines() == ["车上 玻璃起雾", "站台已经看不见了", "手机里那句“到家说一声”"]
    return


testcase lw_t49_act4_catch_ax:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_catch_ax_start")
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["傍晚 小雨", "3 路站牌下", "蓝伞在马路对面"]
    $ assert renpy.showing("bg_bus_stop_rain") and not renpy.showing("shenqing")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    screenshot "99-t49-4-05-a-x"
    click "（往站牌后头退了半步，让开溅起来的泥水。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「随便。」"
    advance until screen "choice" timeout 60
    pause 0.3
    $ assert lw_note_lines() == ["车上 玻璃起雾", "站台已经看不见了", "手机里那句“到家说一声”"]
    click "（把手机调成静音，塞回兜里。）"
    $ persistent.lw_note_auto = True
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_catch_assets_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_scene_visual("a4_05")
    $ lw_sync_scene_audio("a4_05")
    $ assert renpy.loadable("images/bg/bg_10_bus_stop_rain.png")
    $ assert renpy.loadable("video/bg10_bus_stop_rain_loop.webm")
    $ assert renpy.loadable("audio/voice/v_shen_a405_catch.mp3")
    $ assert renpy.loadable("audio/voice/v_xu_a405_catch.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a405_catch.mp3")
    $ assert renpy.loadable("audio/drafts/sfx_rain_umbrella_draft.mp3")
    $ assert LW_AUDIO_BGM_SCENES["a4_05"] == "bgm_rel_b"
    $ lw_visual_on_label("ink_a4_05_a_start")
    $ assert renpy.showing("bg_bus_stop_rain") and renpy.showing("shenqing warm")
    $ lw_audio_on_label("ink_a4_05_a_start")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"]
    $ lw_visual_on_label("ink_a4_05_a_caught")
    $ assert renpy.showing("bg_bus_stop_rain") and renpy.showing("shenqing warm")
    $ lw_audio_on_label("ink_a4_05_a_caught")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_rain_umbrella"]
    $ lw_visual_on_label("ink_a4_05_a_tail")
    $ assert renpy.showing("bg_room_night") and not renpy.showing("shenqing")
    $ lw_visual_on_label("ink_a4_05_b_start")
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye calm")
    $ lw_audio_on_label("ink_a4_05_b_start")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    $ lw_visual_on_label("ink_a4_05_bx_tail")
    $ assert not renpy.showing("xuye")
    $ lw_visual_on_label("ink_a4_05_c_start")
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan calm")
    $ lw_audio_on_label("ink_a4_05_c_start")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ lw_visual_on_label("ink_a4_05_cx_pass")
    $ assert renpy.showing("bg_tailor_closed") and renpy.showing("linxiulan calm")
    $ lw_visual_on_label("ink_a4_05_cx_tail")
    $ assert not renpy.showing("linxiulan")
    $ lw_audio_on_label("ink_a4_05_c_tail")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_sewing"]
    $ lw_voice_on_text("「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a405_catch.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「你姐那些话，你听不进去就不听。可你要是哪天自己的话也听不进去了，记得跟我说一声。我不劝你，我就陪你骂两句。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a405_catch.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「你不用好起来，我才能叫你。你不好，也可以来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a405_catch.mp3"
    $ lw_stop_voice()
    $ persistent.lw_draft_voice = False
    $ lw_apply_accessibility()
    $ lw_voice_on_text("「你不用好起来，我才能叫你。你不好，也可以来。」")
    $ assert not renpy.music.get_playing(channel="voice_ai")
    $ persistent.lw_draft_voice = True
    $ lw_apply_scene_visual("a4_05")
    $ lw_sync_scene_audio("a4_05")
    $ lw_visual_on_label("ink_a4_05_a_start")
    $ lw_visual_on_label("ink_a4_05_a_caught")
    $ lw_audio_on_label("ink_a4_05_a_start")
    $ lw_voice_on_text("「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」")
    "（素材接入自检：公交站小雨微动循环 + 沈青立绘 + 4-05 核心语音）"
    $ lw_stop_all_audio()
    return


testcase lw_t50_act4_catch_assets:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    pause 1.5
    run Start("lw_test_catch_assets_start")
    pause 1.0
    $ assert renpy.showing("bg_bus_stop_rain") and renpy.showing("shenqing warm")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a405_catch.mp3"
    screenshot "100-t50-4-05-busstop"
    advance until screen "main_menu" timeout 60
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_ui_menus_start:
    $ lw_apply_accessibility()
    scene bg paper
    $ persistent.lw_draft_audio = False
    call screen confirm(_("确定要返回标题吗？"), Return("yes"), Return("no"))
    return


testcase lw_t51_ui_paper_menus:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 100
    $ persistent.lw_line_spacing = 1.6
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_reduce_motion = True
    $ lw_apply_accessibility()
    pause 1.5
    screenshot "101-t51-main-menu"
    click "读取存档"
    pause 0.8
    assert screen "load"
    screenshot "102-t51-load"
    click "返回"
    pause 0.6
    assert screen "main_menu"
    click "设置"
    pause 0.8
    assert screen "preferences"
    screenshot "103-t51-preferences"
    click "返回"
    pause 0.6
    assert screen "main_menu"
    run Start("lw_test_ui_menus_start")
    pause 0.8
    assert screen "confirm"
    screenshot "104-t51-confirm"
    click "取消"
    pause 0.6
    advance until screen "main_menu" timeout 30
    $ persistent.lw_draft_audio = True


# ===========================================================================
# D-072 第四幕收束（v1.20）：
#   t52 4-06《泥线》全流程（E-0/A 状态；只读不改轴；手记 / BG-11 / BGM-C 双分层）
#   t53 4-07 E-A1《在门口》→ 结局卡 → 4-08《水位》片尾（结局卡与求助资源段）
#   t54～t59 4-07 其余结局路由（A2 / B1 / B2 / C1 / C2 / E-0 尾版）
#   t60 4-06～4-08 新素材与结局卡表自检（BG-11 / BGM-C / 3 条结局语音 / 环境分流 / 结局卡表）
#   t61 试读结束屏（33 场景文案）+「求助资源」按钮
#   t62 PB-10 快捷栏一键静音（静音 / 取消静音）
# ===========================================================================
label lw_test_mudline_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 3
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 2
    $ inkv_flag_a3_open = True
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = True
    $ inkv_e0_tail = "A"
    $ inkv_ending_id = ""
    $ inkv_ending_tail = ""
    $ inkv_note_self = "还撑得住"
    $ lw_note_reset()
    $ _axes_before = (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place)
    $ lw_apply_scene_visual("a4_06")
    $ lw_sync_scene_audio("a4_06")
    call expression "ink_a4_06_entry" from _lw_test_t52_06
    $ assert (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place) == _axes_before
    $ assert inkv_ending_id == "" and inkv_ending_tail == ""
    $ assert lw_note_lines() == ["水尺上的泥线还在", "桂花开了 落了一地", "今天的水 比泥线低"]
    return


testcase lw_t52_act4_mudline:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_mudline_start")
    pause 1.0
    $ assert renpy.showing("bg_dike_october")
    $ assert renpy.music.get_playing(channel="bgm_l1") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    advance until screen "choice" timeout 60
    pause 0.3
    screenshot "105-t52-4-06-dike"
    click "（在坡道口站了一会儿，才抬脚往上走。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（蹲下来，看脚边石缝里长出来的草。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（往前凑近半步，用指头碰了碰那道泥线。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「姐，我今天出来走了走。」（发给姐姐）"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_to_door_a1_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 3
    $ inkv_exposure_B = 1
    $ inkv_exposure_C = 1
    $ inkv_accuracy_A = 2
    $ inkv_accuracy_B = 1
    $ inkv_accuracy_C = 1
    $ inkv_weight_A = 4
    $ inkv_weight_B = 1
    $ inkv_weight_C = 1
    $ inkv_w1_pick = "A"
    $ inkv_main_line = "A"
    $ inkv_place = 2
    $ inkv_flag_a3_open = True
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ inkv_ending_id = ""
    $ inkv_ending_tail = ""
    $ inkv_note_self = "还撑得住"
    $ lw_note_reset()
    $ _axes_before = (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place)
    $ lw_apply_scene_visual("a4_07")
    $ lw_sync_scene_audio("a4_07")
    call expression "ink_a4_07_entry" from _lw_test_t53_07
    $ assert (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place) == _axes_before
    $ assert inkv_ending_id == "E-A1" and inkv_ending_tail == ""
    $ assert lw_note_lines() == ["十月 周六上午", "门外两只塑料袋", "冰箱上那块还空着"]
    $ assert lw_ending_card_data() == ("在门口", "表从冰箱上拿下来了。冰箱空了半边，贴纸还留着。")
    call screen lw_ending_card
    $ lw_apply_scene_visual("a4_08")
    $ lw_sync_scene_audio("a4_08")
    call expression "ink_a4_08_entry" from _lw_test_t53_08
    $ assert inkv_ending_id == "E-A1" and inkv_ending_tail == ""
    $ assert lw_note_lines() == ["傍晚 安澜堤", "水尺立在那里", "风从江面过来"]
    return


testcase lw_t53_act4_door_a1_and_waterline:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    pause 1.5
    run Start("lw_test_to_door_a1_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-A1"
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing worried") and not renpy.showing("xuye") and not renpy.showing("linxiulan")
    $ assert renpy.music.get_playing(channel="bgm_l1") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    screenshot "106-t53-4-07-e-a1"
    click "（侧过身，把门让开。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（给姐倒了一杯水。）"
    advance until screen "lw_ending_card" timeout 90
    pause 0.4
    $ assert lw_ending_card_data()[0] == "在门口"
    screenshot "107-t53-ending-card"
    click "继续"
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert renpy.showing("bg_dike_evening")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    screenshot "108-t53-4-08-waterline"
    click "（在堤上再站一会儿。）"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_ending_route_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ _mode = getattr(persistent, "lw_test_ending_mode", "E-A2")
    $ inkv_maintenance = 2
    $ inkv_exposure_A = 0
    $ inkv_exposure_B = 0
    $ inkv_exposure_C = 0
    $ inkv_accuracy_A = 0
    $ inkv_accuracy_B = 0
    $ inkv_accuracy_C = 0
    $ inkv_weight_A = 0
    $ inkv_weight_B = 0
    $ inkv_weight_C = 0
    $ inkv_w1_pick = ""
    $ inkv_main_line = ""
    $ inkv_place = 0
    $ inkv_flag_a3_open = False
    $ inkv_flag_b2_pact = False
    $ inkv_flag_c3_took = False
    $ inkv_flag_sank = False
    $ inkv_flag_faked_ticks = False
    $ inkv_flag_cwc02_played = False
    $ inkv_flag_a1_hesitated = False
    $ inkv_flag_e0_happened = False
    $ inkv_e0_tail = ""
    $ inkv_ending_id = ""
    $ inkv_ending_tail = ""
    $ inkv_note_self = "还撑得住"
    $ lw_note_reset()
    if _mode == "E-A2":
        $ inkv_main_line = "A"
        $ inkv_exposure_A = 1
    elif _mode == "E-B1":
        $ inkv_main_line = "B"
        $ inkv_flag_b2_pact = True
        $ inkv_exposure_B = 2
    elif _mode == "E-B2":
        $ inkv_main_line = "B"
        $ inkv_exposure_B = 3
    elif _mode == "E-C1":
        $ inkv_main_line = "C"
        $ inkv_flag_c3_took = True
    elif _mode == "E-C2":
        $ inkv_main_line = "C"
    elif _mode == "E-0":
        $ inkv_main_line = "A"
        $ inkv_flag_a3_open = True
        $ inkv_exposure_A = 3
        $ inkv_accuracy_A = 2
        $ inkv_flag_e0_happened = True
        $ inkv_e0_tail = "A"
    $ _axes_before = (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place)
    $ lw_apply_scene_visual("a4_07")
    $ lw_sync_scene_audio("a4_07")
    call expression "ink_a4_07_entry" from _lw_test_ending_route_07
    $ assert (inkv_maintenance, inkv_exposure_A, inkv_exposure_B, inkv_exposure_C, inkv_accuracy_A, inkv_accuracy_B, inkv_accuracy_C, inkv_weight_A, inkv_weight_B, inkv_weight_C, inkv_w1_pick, inkv_main_line, inkv_place) == _axes_before
    $ assert inkv_ending_id == _mode
    if _mode == "E-0":
        $ assert inkv_ending_tail == "A"
        $ assert lw_note_lines() == ["后来 回到安澜堤", "水尺上的泥线还在", "今天的水 比泥线低"]
        $ assert renpy.showing("bg_dike_late_autumn") and not renpy.showing("xuye") and not renpy.showing("linxiulan") and not renpy.showing("shenqing")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
        $ assert lw_ending_card_data()[0] == "对的那句"
    elif _mode == "E-A2":
        $ assert inkv_ending_tail == ""
        $ assert lw_note_lines() == ["十二月 天冷了", "新表贴在冰箱上", "格子比从前多了一半"]
        $ assert renpy.showing("bg_room_overcast") and not renpy.showing("shenqing") and not renpy.showing("xuye") and not renpy.showing("linxiulan")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    elif _mode == "E-B1":
        $ assert inkv_ending_tail == ""
        $ assert lw_note_lines() == ["十月 晚上九点多", "巷口炒粉摊", "旅行包还靠在门后"]
        $ assert renpy.showing("bg_alley_stall_night") and not renpy.showing("xuye") and not renpy.showing("shenqing")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    elif _mode == "E-B2":
        $ assert inkv_ending_tail == ""
        $ assert lw_note_lines() == ["秋末 窗帘拉着", "外卖盒堆在门口", "分不清上午下午"]
        $ assert renpy.showing("bg_room_winter") and not renpy.showing("xuye") and not renpy.showing("linxiulan") and not renpy.showing("shenqing")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    elif _mode == "E-C1":
        $ assert inkv_ending_tail == ""
        $ assert lw_note_lines() == ["十月 下午 铺子里", "半张工作台", "桌上两碗面 多一个蛋"]
        $ assert renpy.showing("bg_tailor_halfempty") and not renpy.showing("linxiulan") and not renpy.showing("xuye")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    elif _mode == "E-C2":
        $ assert inkv_ending_tail == ""
        $ assert lw_note_lines() == ["十月底 阴天", "门口换了新招牌", "布鞋是新的"]
        $ assert renpy.showing("bg_tailor_dryclean") and not renpy.showing("linxiulan")
        $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ assert renpy.music.get_playing(channel="bgm_l1") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"]
    if _mode == "E-0":
        call screen lw_ending_card
    return


testcase lw_t54_act4_ending_a2:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-A2"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-A2"
    screenshot "114-t54-4-07-e-a2"
    click "（把今天、明天、后天的勾一起打上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（冲阿姨笑了一下。）"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


testcase lw_t55_act4_ending_b1:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-B1"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-B1"
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye soft")
    screenshot "109-t55-4-07-e-b1"
    click "（接过筷子，掰开。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「你走了，我发给谁？」"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


testcase lw_t56_act4_ending_b2:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-B2"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-B2"
    screenshot "115-t56-4-07-e-b2"
    click "「嗯。」"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把窗帘拉开一条缝，看了看外面。）"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


testcase lw_t57_act4_ending_c1:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-C1"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-C1"
    $ assert renpy.showing("bg_tailor_halfempty") and renpy.showing("linxiulan calm")
    screenshot "110-t57-4-07-e-c1"
    click "（把包放在台子底下，坐下来。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「……好。」"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「谢谢林师傅。」"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


testcase lw_t58_act4_ending_c2:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-C2"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-C2"
    screenshot "116-t58-4-07-e-c2"
    click "「好。」"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（把后门钥匙从钥匙串上取下来，放在工作台上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "「林师傅，我走了。」"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


testcase lw_t59_act4_ending_e0:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_note_auto = False
    $ persistent.lw_test_ending_mode = "E-0"
    pause 1.5
    run Start("lw_test_ending_route_start")
    pause 1.0
    advance until screen "choice" timeout 90
    pause 0.3
    $ assert inkv_ending_id == "E-0" and inkv_ending_tail == "A"
    $ assert renpy.showing("bg_dike_late_autumn")
    screenshot "117-t59-4-07-e0"
    click "（蹲下来，把手伸到水面上。）"
    advance until screen "choice" timeout 60
    pause 0.2
    click "（用指头朝水尺比了比。）"
    advance until screen "lw_ending_card" timeout 90
    pause 0.4
    $ assert lw_ending_card_data()[0] == "对的那句"
    click "继续"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_finale_assets_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ assert renpy.loadable("images/bg/bg_11_dike_autumn.png")
    $ assert renpy.loadable("video/bg11_dike_autumn_loop.webm")
    $ assert renpy.loadable("audio/drafts/bgm_night_low_l1_draft.mp3")
    $ assert renpy.loadable("audio/drafts/bgm_night_low_l2_draft.mp3")
    $ assert renpy.loadable("audio/voice/v_shen_a407_door.mp3")
    $ assert renpy.loadable("audio/voice/v_xu_a407_nextday.mp3")
    $ assert renpy.loadable("audio/voice/v_lin_a407_buttons.mp3")
    $ assert LW_AUDIO_BGM_SCENES["a4_06"] == "bgm_night_low" and LW_AUDIO_BGM_SCENES["a4_07"] == "bgm_night_low" and LW_AUDIO_BGM_SCENES["a4_08"] == "bgm_night_low"
    $ lw_apply_scene_visual("a4_06")
    $ assert renpy.showing("bg_dike_october")
    $ lw_sync_scene_audio("a4_06")
    $ assert renpy.music.get_playing(channel="bgm_l1") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"]
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    $ lw_sync_scene_audio("a4_04")
    $ assert not renpy.music.get_playing(channel="bgm_l1")
    $ assert renpy.music.get_playing(channel="bgm_l2") == LW_AUDIO_DRAFT_FILES["bgm_rel_b"]
    $ lw_sync_scene_audio("a4_06")
    $ assert renpy.music.get_playing(channel="bgm_l1") == LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]
    $ lw_audio_on_label("ink_a4_07_e_b1")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    $ lw_audio_on_label("ink_a4_07_e_c1")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ lw_audio_on_label("ink_a4_07_e0_common")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_dike_wind"]
    $ lw_audio_on_label("ink_a4_07_e_a1")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    $ lw_voice_on_text("「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a407_door.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「那就第二天再发。我又不催你。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a407_nextday.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「这筐大的分得不对。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a407_buttons.mp3"
    $ lw_stop_voice()
    $ assert len(LW_ENDING_CARDS) == 7
    $ assert [LW_ENDING_CARDS[k][0] for k in ("E-0", "E-A1", "E-A2", "E-B1", "E-B2", "E-C1", "E-C2")] == ["对的那句", "在门口", "按时", "并排", "没开灯", "有位置", "隔壁"]
    $ assert all(t not in "".join(x) for x in LW_ENDING_CARDS.values() for t in ("Good", "Bad", "True", "分数", "完成度", "%"))
    $ assert len(LW_ENDING_E0_TAIL_LINES) == 3 and all(t not in "".join(LW_ENDING_E0_TAIL_LINES.values()) for t in ("Good", "Bad", "True", "分数", "完成度", "%"))
    $ inkv_ending_id = "E-C1"
    $ assert lw_ending_card_data()[0] == "有位置"
    $ inkv_ending_id = "E-0"
    $ inkv_ending_tail = ""
    $ assert lw_ending_card_data() == LW_ENDING_CARDS["E-0"]
    $ inkv_ending_tail = "A"
    $ assert lw_ending_card_data()[1] == LW_ENDING_E0_TAIL_LINES["A"] and "姐姐没有把表贴回去" in lw_ending_card_data()[1]
    $ inkv_ending_tail = "B"
    $ assert lw_ending_card_data()[1] == LW_ENDING_E0_TAIL_LINES["B"] and "回来一个：嗯" in lw_ending_card_data()[1]
    $ inkv_ending_tail = "C"
    $ assert lw_ending_card_data()[1] == LW_ENDING_E0_TAIL_LINES["C"] and "谁也没有催谁" in lw_ending_card_data()[1]
    $ inkv_ending_tail = ""
    $ lw_apply_scene_visual("a4_08")
    $ assert renpy.showing("bg_dike_evening")
    $ lw_visual_on_label("ink_a4_07_e_c1")
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_c1")
    $ assert renpy.showing("bg_tailor_halfempty") and renpy.showing("linxiulan soft")
    $ lw_visual_on_label("ink_a4_07_e_b1")
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye soft") and not renpy.showing("linxiulan")
    $ lw_visual_on_label("ink_a4_07_e_a2")
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm") and not renpy.showing("xuye")
    $ lw_stop_all_audio()
    return


testcase lw_t60_act4_finale_assets:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_finale_assets_start")
    pause 1.0
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


label lw_test_reading_end_start:
    $ lw_apply_accessibility()
    scene bg paper
    call screen lw_reading_end
    return


testcase lw_t61_reading_end_and_resources:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 100
    pause 1.5
    run Start("lw_test_reading_end_start")
    pause 1.0
    assert screen "lw_reading_end"
    screenshot "111-t61-reading-end"
    click "求助资源"
    pause 0.6
    assert screen "lw_resources"
    screenshot "112-t61-resources"
    click "返回"
    pause 0.5
    assert screen "lw_reading_end"
    click "返回标题"
    pause 0.6
    advance until screen "main_menu" timeout 30
    $ persistent.lw_draft_audio = True


label lw_test_mute_start:
    $ lw_apply_accessibility()
    $ lw_apply_scene_visual("a4_06")
    $ lw_sync_scene_audio("a4_06")
    "（一键静音自检：快捷栏右侧「静音 / 取消静音」。）"
    return


testcase lw_t62_ui_quick_mute:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ persistent.lw_font_scale = 100
    pause 1.5
    run Start("lw_test_mute_start")
    pause 1.0
    $ assert not lw_all_muted()
    screenshot "113-t62-quick-menu-mute"
    click "静音"
    pause 0.4
    $ assert lw_all_muted()
    click "取消静音"
    pause 0.4
    $ assert not lw_all_muted()
    ## D-074：鼠标点过快捷栏按钮后键盘焦点留在该按钮上（Space/Enter 会再次触发它而非推进对话），
    ## 这里用鼠标点对话区推进并回到主菜单，验证真实鼠标阅读路径。
    click pos (640, 300)
    advance until screen "main_menu" timeout 60
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# D-074：内部阅读体验走查（快捷栏统一字号 / 历史屏自适应与阅读字号联动 / 175% 历史屏）
label lw_test_polish_start:
    $ lw_apply_accessibility()
    scene bg paper
    "傍晚的江水退下去一截，堤坡上留着一条发暗的泥线。"
    "你把外套的拉链往上拉了拉，站在水尺旁边看了一会儿。风从江面上过来，带着一点潮气，吹得桂树叶哗啦响。"
    "“今天的水，比泥线低。”"
    "你在堤上又站了一会儿，才顺着台阶往下走。"
    return


testcase lw_t63_ui_reading_polish:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_font_scale = 100
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_line_spacing = 1.6
    $ persistent.lw_text_speed = 40
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()
    $ assert style.quick_button_text.size == 19
    $ assert gui.history_height is None and gui.history_spacing > 0
    $ assert style.history_text.size == 24 and style.history_name_text.size == 20
    pause 1.5
    run Start("lw_test_polish_start")
    pause 1.0
    assert screen "say"
    advance
    pause 0.4
    advance
    pause 0.4
    $ assert len(_history_list) >= 2
    screenshot "118-t63-quick-menu-100"
    click "历史"
    pause 0.8
    assert screen "history"
    screenshot "119-t63-history-100"
    click "返回"
    pause 0.5
    $ persistent.lw_font_scale = 175
    $ persistent.lw_font_choice = "serif"
    $ persistent.lw_line_spacing = 1.8
    $ lw_apply_accessibility()
    $ assert style.say_dialogue.size == 42 and style.history_text.size == 42 and style.history_name_text.size == 35
    $ assert style.history_text.font == style.say_dialogue.font
    $ assert style.quick_button_text.size == 19
    pause 0.5
    screenshot "120-t63-quick-menu-175"
    click "历史"
    pause 0.8
    assert screen "history"
    screenshot "121-t63-history-175"
    click "返回"
    pause 0.5
    advance until screen "main_menu" timeout 60
    $ persistent.lw_font_scale = 100
    $ persistent.lw_font_choice = "sans"
    $ persistent.lw_line_spacing = 1.6
    $ lw_apply_accessibility()


# ===========================================================================
# D-081 素材补齐包自检（2026-12-20）：立绘 6 张变体 + 老吴、9 段静帧微动转正、
# 6 环境音 / 10 SFX / 14 语音、按台词触发立绘（LW_VISUAL_TEXT_CUES）、标签级环境切换
# ===========================================================================
label lw_test_d081_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 音频映射：label 级环境切换 / 短音效 / 台词级语音 ——
    $ lw_sync_scene_audio("a1_02")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_library"]
    $ lw_audio_on_label("ink_a1_02_scene_start")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_book_page"]
    $ lw_audio_on_label("ink_sample_scene_entry")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_pencil"]
    $ lw_sync_scene_audio("a2_09")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_night_low"]
    $ lw_audio_on_label("ink_a2_09_w_a")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_sister_home"]
    $ lw_audio_on_label("ink_a2_09_w_b")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_mudflat"]
    $ lw_audio_on_label("ink_a2_09_w_c")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ lw_audio_on_label("ink_a3_01_levee_morning")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_flood_river"]
    $ lw_audio_on_label("ink_a3_01_library_arrive")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_library"]
    $ lw_audio_on_label("ink_a3_01_noon_street")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_day"]
    $ lw_audio_on_label("ink_a3_04_day_one")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_day"]
    $ lw_audio_on_label("ink_a3_04_c_knock_1")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ lw_audio_on_label("ink_a3_05_on_dike")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_flood_river"]
    $ lw_audio_on_label("ink_a3_05_tail")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_night"]
    $ lw_audio_on_label("ink_a4_03_a_knock")
    $ assert renpy.music.get_playing(channel="sfx_daily") == LW_AUDIO_DRAFT_FILES["sfx_knock"]

    # —— 2. 台词级语音（LW_VOICE_TEXT_CUES，14 条新增抽样 4 条） ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「表上的勾，这周别忘了打。」姐姐帮你把包带理好，「姐每周都看啊。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a205_ticks.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我住 7 号楼，一楼。」他朝身后的门洞扬了扬下巴，「许野。言午许，野外的野。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a104_name.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_afraid.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「我年轻的时候，也在这堤上坐到半夜过。」她捧着缸子，看着前头，没有往下解释，「坐吧。我不催你。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a308_sit.mp3"
    $ lw_stop_voice()

    # —— 3. 画面 1：1-02 图书馆·老吴（新角色立绘）——
    $ lw_apply_scene_visual("a1_02")
    $ lw_visual_on_label("ink_a1_02_scene_start")
    $ lw_sync_scene_audio("a1_02")
    $ lw_audio_on_label("ink_a1_02_scene_start")
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu calm")
    "（D-081 自检 1：1-02 图书馆·老吴 + 翻页音效 + 图书馆环境）"

    # —— 4. 画面 2：3-08 堤上夜·台词触发三人换位（姐姐 → 许野 → 林师傅）——
    $ lw_apply_scene_visual("a3_08")
    $ lw_sync_scene_audio("a3_08")
    $ lw_visual_on_text("是姐姐。她没穿外套，只穿着一件薄毛衣，手里拎着个塑料袋，里面窸窸窣窣的。她坐下来以后，没有看你，只把袋口解开，从里头摸出一条薄外套，抖开，搭在你肩上。")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_text("是许野。他穿着那件洗得发白的工装外套，肩膀上还沾着一点机油印子，手里拎着两瓶水。他在你旁边坐下，把其中一瓶放在你脚边的石阶上，瓶盖已经拧松了。")
    $ assert renpy.showing("xuye calm") and not renpy.showing("shenqing")
    $ lw_visual_on_text("是林师傅。她走得很慢，手里拿着一只搪瓷缸，走到石阶边，先把手里的东西放下，才慢慢坐下来。")
    $ assert renpy.showing("linxiulan calm") and not renpy.showing("xuye")
    "（D-081 自检 2：3-08 堤上夜·林师傅）"

    # —— 5. 画面 3/4：3-04 关着的门·开门（柔）→ 说话（平静）——
    $ lw_apply_scene_visual("a3_04")
    $ lw_visual_on_label("ink_a3_04_c_knock")
    $ assert renpy.showing("bg_tailor_outside")
    $ lw_visual_on_label("ink_a3_04_c_knock_1")
    $ lw_audio_on_label("ink_a3_04_c_knock_1")
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan soft")
    "（D-081 自检 3：3-04 进屋·林师傅·柔）"
    $ lw_visual_on_label("ink_a3_04_c_knock_2")
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan calm")
    "（D-081 自检 4：3-04 林师傅·平静）"
    $ lw_visual_on_label("ink_a3_04_tail")
    $ assert renpy.showing("bg_tailor_outside") and not renpy.showing("linxiulan")

    # —— 6. 画面 5：3-05 巡堤·堤上夜·许野 ——
    $ lw_apply_scene_visual("a3_05")
    $ lw_visual_on_label("ink_a3_05_alley")
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye calm")
    $ lw_visual_on_label("ink_a3_05_on_dike")
    $ lw_sync_scene_audio("a3_05")
    $ lw_audio_on_label("ink_a3_05_on_dike")
    $ assert renpy.showing("bg_dike_night") and renpy.showing("xuye calm")
    $ renpy.pause(2.0)
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_flood_river"], (renpy.music.get_playing(channel="amb"), lw_current_amb_key)
    "（D-081 自检 5：3-05 堤上夜·许野 + 涨水期江声环境）"

    # —— 7. 画面 6：4-07 E-A1 在门口·沈青·温和笑 ——
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_a1")
    $ lw_sync_scene_audio("a4_07")
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    "（D-081 自检 6：4-07 E-A1 在门口·沈青）"
    $ lw_stop_all_audio()
    return


testcase lw_t65_d081_asset_pack:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d081_start")
    pause 1.0
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu calm")
    screenshot "122-t65-1-02-laowu"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_steps_night") and renpy.showing("linxiulan calm") and not renpy.showing("shenqing") and not renpy.showing("xuye")
    screenshot "123-t65-3-08-linxiulan"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan soft")
    screenshot "124-t65-3-04-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan calm")
    screenshot "125-t65-3-04-linxiulan-calm"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_night") and renpy.showing("xuye calm")
    screenshot "126-t65-3-05-xuye"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    screenshot "127-t65-4-07-e-a1-shenqing"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-082 素材打磨第二轮自检：老吴·温和立绘、24 条逐句表情 cue、5 条高光语音、amb2 环境叠层
# ===========================================================================
init python:
    def lw_test_audio_reset():
        """D-082 测试辅助：硬停 amb / amb2 并清空状态键。
        无音频时钟推进的环境里，淡出交接不会完成，需先归零再验证「场景/label → 通道文件」映射。"""
        renpy.music.stop(channel="amb", fadeout=0.0)
        renpy.music.stop(channel="amb2", fadeout=0.0)
        store.lw_current_amb_key = ""
        store.lw_current_amb2_key = ""


label lw_test_d082_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 新资产可加载 / 已登记（瞬时断言，不占停顿）——
    $ assert renpy.loadable("images/chars/ch_laowu_soft.png")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in ("v_shen_a403_notmuch", "v_lin_a206_later", "v_lin_a401_halfday", "v_xu_a301_notpush", "v_wu_a302_slow"))
    $ assert all(n in LW_AUDIO_MIX_DB for n in ("audio/voice/v_shen_a403_notmuch.mp3", "audio/voice/v_lin_a206_later.mp3", "audio/voice/v_lin_a401_halfday.mp3", "audio/voice/v_xu_a301_notpush.mp3", "audio/voice/v_wu_a302_slow.mp3"))
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())

    # —— 2. 画面 1/2：1-02 图书馆·老吴 平静 → 温和（新立绘）——
    $ lw_apply_scene_visual("a1_02")
    $ lw_visual_on_label("ink_a1_02_scene_start")
    $ lw_sync_scene_audio("a1_02")
    $ lw_audio_on_label("ink_a1_02_scene_start")
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu calm")
    "（D-082 自检 1：1-02 图书馆·老吴·平静）"
    $ lw_visual_on_text("「你这两天脸色不大好。」老吴把饭盒盖扣上，「早饭吃了没有？」")
    $ assert renpy.showing("laowu soft") and not renpy.showing("laowu calm")
    "（D-082 自检 2：1-02 图书馆·老吴·温和）"

    # —— 3. 画面 3/4：1-05 裁缝铺·林师傅 审视 → 温和 → 平静 → 温和 ——
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_label("ink_a1_05_scene_start")
    $ lw_sync_scene_audio("a1_05")
    $ assert renpy.showing("bg_tailor_morning") and renpy.showing("linxiulan calm")
    $ lw_visual_on_text("「剪歪了。」她翻起裤脚给你看，「这么长一截线，走的是斜的。你拿什么剪的？」")
    $ assert renpy.showing("linxiulan stern")
    "（D-082 自检 3：1-05 林师傅·审视）"
    $ lw_visual_on_text("「脸色跟布头似的。」她瞥了你一眼，「早饭吃了没有？没吃先去巷口买个包子，我不差你这两分钟。」")
    $ assert renpy.showing("linxiulan soft") and not renpy.showing("linxiulan stern")
    "（D-082 自检 4：1-05 林师傅·温和）"
    $ lw_visual_on_text("「布料本来就不经折腾。」她拿起一只粉饼，在裤脚上比了比，「这样吧，我往里再收半公分，把歪的那道压进去。看不出来。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_text("「下回别自己动剪子。衣裳不比别的，剪错了，接不回去。」")
    $ assert renpy.showing("linxiulan soft")

    # —— 4. 2-04 / 3-01 许野·安静；4-03 沈青 worried → warm ——
    $ lw_apply_scene_visual("a2_04")
    $ lw_visual_on_label("ink_a2_04_b_out")
    $ lw_visual_on_text("「你看，」他把声音放低，「是不是假的。」")
    $ assert renpy.showing("xuye soft")
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_label("ink_a3_01_pause_steps")
    $ lw_sync_scene_audio("a3_01")
    $ assert renpy.showing("bg_library_flood") and renpy.showing("xuye calm")
    $ lw_visual_on_text("「前天晚上给你发了条消息。」他忽然开口，眼睛看着雨里的堤那头。")
    $ assert renpy.showing("xuye soft")
    $ lw_visual_on_text("「我还以为你回你姐那儿了。」他说这话的时候语气很平常，跟问今天吃了没一样。他拧开瓶盖，喝了一口，也没看你，「没催你。就是问一声。」")
    $ assert renpy.showing("xuye soft")
    "（D-082 自检 5：3-01 图书馆门口·许野·安静）"
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_label("ink_a4_03_c_yes_talk")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_text("「姐又想给你排个一二三了。」她说，嘴角扯了一下，笑得不太像笑，「早睡啊，按时吃饭啊，中午下楼走二十分钟啊。姐这一路过来，背了一肚子的话，刚才在门口一站，全忘了。」")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_text("「你这周还能下楼买盐，还能在巷子里站一会儿。」她说得很慢，「姐听着，觉得这已经不算少了。」")
    $ assert renpy.showing("shenqing warm") and not renpy.showing("shenqing worried")

    # —— 5. 画面 6：3-02 图书馆二楼·老吴·温和（新立绘）——
    $ lw_apply_scene_visual("a3_02")
    $ lw_visual_on_label("ink_a3_02_call2")
    $ lw_sync_scene_audio("a3_02")
    $ lw_audio_on_label("ink_a3_02_call2")
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu calm")
    $ lw_visual_on_text("你下楼接过话筒。老吴没走，站在旁边擦他的搪瓷杯，擦了两下，低声说：「第三回了啊，今天。」他把杯子放下，又嘟囔了一句，「你脸色不好。楼上那点活儿，慢慢干。」")
    $ assert renpy.showing("laowu soft")
    "（D-082 自检 6：3-02 图书馆二楼·老吴·温和）"

    # —— 6. 画面 7：4-05 C 支·林师傅 平静 → 温和（复用台词在 4-07 E-0 C 也为 soft）——
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_label("ink_a4_05_c_start")
    $ lw_sync_scene_audio("a4_05")
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan calm")
    $ lw_visual_on_text("「你不用好起来，我才能叫你。你不好，也可以来。」")
    $ assert renpy.showing("linxiulan soft")
    "（D-082 自检 7：4-05 C 支·林师傅·温和）"

    # —— 7. 5 条新语音按台词原文触发（含刚才 3-02 老吴那句）——
    $ lw_stop_voice()
    $ lw_voice_on_text("「你这周还能下楼买盐，还能在巷子里站一会儿。」她说得很慢，「姐听着，觉得这已经不算少了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_notmuch.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("她低头看了看手里的蒲扇：「没什么好的。就那么过。衣裳破了就补。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a206_later.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「我就想，开半天也是开。开半天，下午回去躺着，谁也不欠谁的。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a401_halfday.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「我还以为你回你姐那儿了。」他说这话的时候语气很平常，跟问今天吃了没一样。他拧开瓶盖，喝了一口，也没看你，「没催你。就是问一声。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a301_notpush.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("你下楼接过话筒。老吴没走，站在旁边擦他的搪瓷杯，擦了两下，低声说：「第三回了啊，今天。」他把杯子放下，又嘟囔了一句，「你脸色不好。楼上那点活儿，慢慢干。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a302_slow.mp3"
    $ lw_stop_voice()

    # —— 8. amb2 第二层环境叠层（场景级 / label 级 / 回落 / 停叠层）——
    # 注：先硬停归零（音频时钟不推进时淡出交接不会完成），再验证映射与状态键。
    $ assert LW_AUDIO_OVERLAY_SCENES["a1_02"] == ("amb_alley_voices", 0.16)
    $ assert LW_AUDIO_OVERLAY_SCENES["a2_02"] == ("amb_alley_voices", 0.16)
    $ assert LW_AUDIO_OVERLAY_SCENES["a2_08"] == ("amb_alley_voices", 0.18)
    $ assert LW_AUDIO_OVERLAY_SCENES["a4_01"] == ("amb_alley_voices", 0.16)
    $ assert LW_AUDIO_OVERLAY_SCENES["a4_04"] == ("amb_alley_voices", 0.14)
    $ assert "ink_a3_01_rain_and_umbrella" in LW_AUDIO_OVERLAY_LABELS and LW_AUDIO_OVERLAY_LABELS["ink_a3_01_rain_and_umbrella"] is None
    $ assert "ink_a4_05_cx_tail" in LW_AUDIO_OVERLAY_LABELS and LW_AUDIO_OVERLAY_LABELS["ink_a4_05_cx_tail"] is None
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a4_05_c_start"] == ("amb_sewing_far", 0.20)
    # 8.1 场景级：a2_02 → amb=amb_tailor + amb2=amb_alley_voices
    $ lw_test_audio_reset()
    $ lw_sync_scene_audio("a2_02")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"], ("amb", renpy.music.get_playing(channel="amb"))
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2", renpy.music.get_playing(channel="amb2"))
    $ assert store.lw_current_amb_key == "amb_tailor" and store.lw_current_amb2_key == "amb_alley_voices"
    # 8.2 label 级换环境 + 保留叠层
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a3_01_library_arrive")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_library"], ("amb@lib", renpy.music.get_playing(channel="amb"))
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@lib", renpy.music.get_playing(channel="amb2"))
    # 8.3 label 级起雨：环境切 amb_rain，叠层停
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a3_01_rain_and_umbrella")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_rain"], ("amb@rain", renpy.music.get_playing(channel="amb"))
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    # 8.4 场景级无叠层：a4_05 → amb=amb_alley_day，amb2 停
    $ lw_test_audio_reset()
    $ lw_sync_scene_audio("a4_05")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_day"]
    $ assert not renpy.music.get_playing(channel="amb2")
    # 8.5 4-05 C 支开场：amb=amb_tailor + amb2=amb_alley_day；cx_tail 回落无叠层
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a4_05_c_start")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"]
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a4_05_cx_tail")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_alley_day"]
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    # 8.6 停叠层动作清状态键
    $ lw_apply_amb_overlay(("amb_alley_voices", 0.16))
    $ assert store.lw_current_amb2_key == "amb_alley_voices"
    $ lw_apply_amb_overlay(None)
    $ assert store.lw_current_amb2_key == ""
    $ lw_stop_all_audio()
    return


testcase lw_t66_d082_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d082_start")
    pause 1.0
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu calm")
    screenshot "128-t66-1-02-laowu-calm"
    advance
    pause 0.3
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu soft")
    screenshot "129-t66-1-02-laowu-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_morning") and renpy.showing("linxiulan stern")
    screenshot "130-t66-1-05-linxiulan-stern"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_morning") and renpy.showing("linxiulan soft")
    screenshot "131-t66-1-05-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_library_flood") and renpy.showing("xuye soft")
    screenshot "132-t66-3-01-xuye-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu soft")
    screenshot "133-t66-3-02-laowu-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan soft")
    screenshot "134-t66-4-05-linxiulan-soft"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-083 素材打磨第三轮自检：老吴·严肃/疲惫立绘、58 条新逐句表情 cue（28 → 86）、6 条高光语音（26 → 32）、
# 三条独立第二层环境声（amb_alley_voices / amb_sewing_far / amb_eaves_drip）与 amb2 重新布线
# ===========================================================================
label lw_test_d083_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 新资产可加载 / 已登记 / 计数 ——
    $ assert renpy.loadable("images/chars/ch_laowu_stern.png")
    $ assert renpy.loadable("images/chars/ch_laowu_tired.png")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in ("v_lin_a202_nopush", "v_lin_a407_three_months", "v_xu_a305_anyway", "v_shen_a307_dunno", "v_shen_a307_tighter", "v_wu_a301_wholefloor"))
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[k]) for k in ("amb_alley_voices", "amb_sewing_far", "amb_eaves_drip"))
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in ("v_lin_a202_nopush", "v_lin_a407_three_months", "v_xu_a305_anyway", "v_shen_a307_dunno", "v_shen_a307_tighter", "v_wu_a301_wholefloor"))
    $ assert all(LW_AUDIO_DRAFT_FILES[k] in LW_AUDIO_MIX_DB for k in ("amb_alley_voices", "amb_sewing_far", "amb_eaves_drip"))
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())

    # —— 2. 1-02 图书馆·老吴：疲惫（新立绘）→ 平静 → 疲惫（新立绘）——
    $ lw_apply_scene_visual("a1_02")
    $ lw_visual_on_label("ink_a1_02_scene_start")
    $ lw_sync_scene_audio("a1_02")
    $ lw_audio_on_label("ink_a1_02_scene_start")
    $ assert renpy.showing("laowu calm")
    $ lw_visual_on_text("「催什么。」老吴吹了吹杯口的枸杞，「书架还没刷漆呢。说是九月搬，我看悬。搬过去也好，那边窗户大。」")
    $ assert renpy.showing("laowu tired") and not renpy.showing("laowu calm")
    "（D-083 自检 1：1-02 图书馆·老吴·疲惫）"
    $ lw_visual_on_text("吃完，老吴说：「下午有个小孩老来问那套《十万个为什么》，你帮着看看。」")
    $ assert renpy.showing("laowu calm") and not renpy.showing("laowu tired")
    "（D-083 自检 2：1-02 图书馆·老吴·平静）"
    $ lw_visual_on_text("「嗯。」他把搪瓷杯里最后一口水喝完，「明天那批旧书还过不完？」")
    $ assert renpy.showing("laowu tired")
    "（D-083 自检 3：1-02 图书馆·老吴·疲惫）"

    # —— 3. 3-01 图书馆门口·老吴：平静 → 严肃（涨水搬书，新立绘）+ amb2=amb_alley_voices ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_label("ink_a3_01_library_arrive")
    $ lw_audio_on_label("ink_a3_01_library_arrive")
    $ assert renpy.showing("laowu calm")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_library"]
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_visual_on_text("「一楼靠地的，全搬。」老吴把蛇皮袋往沙袋堆上一压，拍了拍手上的沙，「合订本先搬，那些泡不起。别的书泡了还能晾，合订本泡了就是一堆纸浆。」")
    $ assert renpy.showing("laowu stern") and not renpy.showing("laowu calm")
    "（D-083 自检 4：3-01 图书馆门口·老吴·严肃）"
    $ lw_visual_on_text("十点多，二楼的旧书整理室已经码起了一排小山。合订本按年份，报纸按月份，斜着靠稳，压上镇纸。老吴上来瞧了一眼，数了数，说：「行。比我自己摆得齐。」")
    $ assert renpy.showing("laowu calm") and not renpy.showing("laowu stern")
    # 雨停之后（xuye_arrives）：amb2 换成屋檐滴水
    $ lw_test_audio_reset()
    $ lw_visual_on_label("ink_a3_01_xuye_arrives")
    $ lw_audio_on_label("ink_a3_01_xuye_arrives")
    $ assert renpy.showing("xuye calm") or renpy.showing("xuye soft")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_eaves_drip"], ("amb2@xuye", renpy.music.get_playing(channel="amb2"))
    $ lw_visual_on_text("「那就再说。」他抬起头，「到时候你想回来，就回来。想换个地方，就去换个地方。反正不会比眼下更差。」")
    $ assert renpy.showing("xuye soft")

    # —— 4. 3-05 巡堤·许野：认真 ↔ 疲惫 ——
    $ lw_apply_scene_visual("a3_05")
    $ lw_visual_on_label("ink_a3_05_talk")
    $ assert renpy.showing("xuye calm")
    $ lw_visual_on_text("「那就再说。」他抬起头，「到时候你想回来，就回来。想换个地方，就去换个地方。反正不会比眼下更差。」")
    $ assert renpy.showing("xuye soft") and not renpy.showing("xuye calm")
    "（D-083 自检 5：3-05 巡堤·许野·认真）"
    $ lw_visual_on_text("他顿了一下，自己先摇了摇头：「我知道不一样。换个地方，也不见得就好了。可我想不出别的办法。」")
    $ assert renpy.showing("xuye tired") and not renpy.showing("xuye soft")
    "（D-083 自检 6：3-05 巡堤·许野·疲惫）"
    $ lw_visual_on_text("「行。」他说，「上回你说不想再那样待下去的时候，我就想过，你不一定肯走。」")
    $ assert renpy.showing("xuye soft")

    # —— 5. 3-07 空白的表·沈青：温和 → 担忧 → 温和 ——
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_label("ink_a3_07_lunch")
    $ assert renpy.showing("shenqing warm")
    $ lw_visual_on_text("「小禾，」她说，「你告诉姐，这上面哪几个勾是真的？」")
    $ assert renpy.showing("shenqing worried") and not renpy.showing("shenqing warm")
    "（D-083 自检 7：3-07 沈青·担忧）"
    $ lw_visual_on_label("ink_a3_07_c_yes_2")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_text("「你先吃饭。」她说，「姐不问了。今天不问。」")
    $ assert renpy.showing("shenqing warm") and not renpy.showing("shenqing worried")
    "（D-083 自检 8：3-07 沈青·温和）"

    # —— 6. 4-01 木牌·林师傅：平静 → 温和 → 平静（进店后）+ amb2=amb_alley_voices ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_01")
    $ lw_visual_on_label("ink_a4_01_inside")
    $ lw_sync_scene_audio("a4_01")
    $ assert renpy.showing("linxiulan calm")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_visual_on_text("「你要是不想说话，就不说。坐着看外头也行。门口那点太阳，一会儿就晒到台阶上了。」")
    $ assert renpy.showing("linxiulan soft") and not renpy.showing("linxiulan calm")
    "（D-083 自检 9：4-01 裁缝铺·林师傅·温和）"
    $ lw_visual_on_text("「来，帮我个忙。」她把竹筐往你这边推了一下，「深色一格，浅色一格。拿不准的，先放边上那只小碗里。不着急，一颗一颗来。」")
    $ assert renpy.showing("linxiulan calm")

    # —— 7. 3-04 关着的门：雨后 c_knock_2 林师傅 calm → soft；tail amb2=amb_sewing_far ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_04")
    $ lw_visual_on_label("ink_a3_04_c_knock_2")
    $ lw_audio_on_label("ink_a3_04_c_knock_2")
    $ assert renpy.showing("linxiulan calm")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_eaves_drip"], ("amb2@304", renpy.music.get_playing(channel="amb2"))
    $ lw_visual_on_text("「怕就对了。」她扯了扯嘴角，「我又不是铁打的。你也不是。」")
    $ assert renpy.showing("linxiulan soft") and not renpy.showing("linxiulan calm")
    "（D-083 自检 10：3-04 关着的门·林师傅·温和）"
    $ lw_visual_on_text("「我也有躺在床上起不来的时候。这三天牌挂着，你就当我也歇了三天。歇够了我自己会开门。不用你替我看门。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a3_04_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@304tail", renpy.music.get_playing(channel="amb2"))

    # —— 8. 4-02 十点前·许野：疲惫 → 平静 → 认真 ——
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    $ assert renpy.showing("xuye calm")
    $ lw_visual_on_text("「我那个包，你看见了。」他忽然说。")
    $ assert renpy.showing("xuye soft") and not renpy.showing("xuye calm")
    "（D-083 自检 11：4-02 十点前·许野·认真）"
    $ lw_visual_on_text("「生什么气。我自己还经常忘了吃饭。」他拿筷子敲了一下盘子边，「本来就是最低限度的。能发就发，发不了就算。」")
    $ assert renpy.showing("xuye calm")

    # —— 9. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「起不来就起不来。」她说，「上午没有，就下午。我是问你，又不是给你派活。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a202_nopush.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「头我不留了，台子给你留三个月。能不能干下去，看你自己。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a407_three_months.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「那就再说。」他抬起头，「到时候你想回来，就回来。想换个地方，就去换个地方。反正不会比眼下更差。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a305_anyway.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐不知道该怎么接你这句话。」她说，「姐想了两个月，就想着把这张表再画细一点。这一层，姐没想到。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_dunno.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐天天打电话，天天问你打没打勾。姐以为是在帮你。」她笑了一下，笑得很短，「是不是把你逼得更紧了？」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_tighter.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「一楼靠地的，全搬。」老吴把蛇皮袋往沙袋堆上一压，拍了拍手上的沙，「合订本先搬，那些泡不起。别的书泡了还能晾，合订本泡了就是一堆纸浆。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_wholefloor.mp3"
    $ lw_stop_voice()

    # —— 10. amb2 三条新环境声的接线与切换 ——
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_01_xuye_arrives"] == ("amb_eaves_drip", 0.16)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_02_call2"] == ("amb_alley_voices", 0.14)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_04_tail"] == ("amb_sewing_far", 0.22)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a4_05_cx_pass"] == ("amb_alley_voices", 0.16)
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a3_04_day_two")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_eaves_drip"], ("amb2@daytwo", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a4_05_cx_work")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_tailor"]
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@cxwork", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_audio_on_label("ink_a3_02_call2")
    $ assert renpy.music.get_playing(channel="amb") == LW_AUDIO_DRAFT_FILES["amb_library"]
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_stop_all_audio()
    return


testcase lw_t67_d083_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d083_start")
    pause 1.0
    $ assert renpy.showing("laowu tired")
    screenshot "135-t67-1-02-laowu-tired"
    advance
    pause 0.3
    $ assert renpy.showing("laowu calm")
    screenshot "136-t67-1-02-laowu-calm"
    advance
    pause 0.3
    $ assert renpy.showing("laowu tired")
    screenshot "137-t67-1-02-laowu-tired2"
    advance
    pause 0.3
    $ assert renpy.showing("laowu stern")
    screenshot "138-t67-3-01-laowu-stern"
    advance
    pause 0.3
    $ assert renpy.showing("xuye soft")
    screenshot "139-t67-3-05-xuye-soft"
    advance
    pause 0.3
    $ assert renpy.showing("xuye tired")
    screenshot "140-t67-3-05-xuye-tired"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing worried")
    screenshot "141-t67-3-07-shenqing-worried"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing warm")
    screenshot "142-t67-3-07-shenqing-warm"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan soft")
    screenshot "143-t67-4-01-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan soft")
    screenshot "144-t67-3-04-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("xuye soft")
    screenshot "145-t67-4-02-xuye-soft"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# D-084 入口回归：主菜单「开始」直接进入完整四幕（总警告 → 第一幕章节卡 → 1-01 首个选项），
# 不再落入 Phase 6 最小原型循环（1-03 + CW-02 占位 → 「原型演示结束」）
testcase lw_t68_entry_full_story:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_show_cast_intro = False   # D-110：t68 只验证「开始 → 章节卡 → 1-01」路径
    pause 1.8
    assert screen "main_menu"
    screenshot "146-t68-main-menu"
    click "开始"
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 1.0
    assert screen "lw_chapter_card"
    $ assert not renpy.get_screen("lw_scene_prompt_103")
    screenshot "147-t68-chapter-card-act1"
    click "继续"
    pause 1.0
    advance until screen "choice" timeout 60
    pause 0.3
    assert screen "choice"
    $ assert not renpy.get_screen("lw_proto_end")
    screenshot "148-t68-1-01-choice"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0


# ===========================================================================
# D-084 素材打磨第四轮自检：5 条高光语音（32 → 37）+ amb2 第二层环境叠层扩面
# ===========================================================================
label lw_test_d084_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 新资产可加载 / 已登记 / 计数 ——
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in ("v_xu_a303_fine", "v_shen_a403_doorstep", "v_shen_a208_empty", "v_wu_a102_shelf", "v_wu_a302_heart"))
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in ("v_xu_a303_fine", "v_shen_a403_doorstep", "v_shen_a208_empty", "v_wu_a102_shelf", "v_wu_a302_heart"))
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())
    $ assert len(LW_AUDIO_OVERLAY_SCENES) == 15, len(LW_AUDIO_OVERLAY_SCENES)

    # —— 2. 5 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「哎。」他说，「这样也挺好的。谁也不用装。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a303_fine.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐就不进去了。你开个门，姐搁在门口就走。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_doorstep.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「这三天……怎么都空着？」她的声音轻下来，像怕惊着什么，「怎么了？」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a208_empty.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「催什么。」老吴吹了吹杯口的枸杞，「书架还没刷漆呢。说是九月搬，我看悬。搬过去也好，那边窗户大。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a102_shelf.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("老吴把搪瓷杯端起来，慢悠悠地说了一句：「你姐啊，是真心疼你。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a302_heart.mp3"
    $ lw_stop_voice()

    # —— 3. amb2 扩面：1-04 巷口（场景级人声 → 上楼停）——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a1_04")
    $ lw_sync_scene_audio("a1_04")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@104", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a1_04_upstairs")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == "", ("amb2@104up", renpy.music.get_playing(channel="amb2"))

    # —— 4. 1-05 裁缝铺（场景级缝纫机 → 出铺改巷口人声）——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a1_05")
    $ lw_sync_scene_audio("a1_05")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@105", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a1_05_leave_shop")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@105leave", renpy.music.get_playing(channel="amb2"))

    # —— 5. 2-02 进店改缝纫机（label 级覆盖场景级）→ 收尾回巷口人声 ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a2_02")
    $ lw_sync_scene_audio("a2_02")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_audio_on_label("ink_a2_02_scene_start")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@202", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a2_02_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@202tail", renpy.music.get_playing(channel="amb2"))

    # —— 6. 4-01 进店 / 出铺；4-04 进铺 / 出铺 ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_01")
    $ lw_sync_scene_audio("a4_01")
    $ lw_audio_on_label("ink_a4_01_inside")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@401in", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_01_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@401tail", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_04")
    $ lw_sync_scene_audio("a4_04")
    $ lw_audio_on_label("ink_a4_04_arrive")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@404in", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_04_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@404tail", renpy.music.get_playing(channel="amb2"))
    $ lw_stop_all_audio()
    return


testcase lw_t69_d084_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d084_start")
    pause 1.0
    $ assert LW_AUDIO_OVERLAY_SCENES["a1_04"] == ("amb_alley_voices", 0.14)
    $ assert LW_AUDIO_OVERLAY_SCENES["a1_05"] == ("amb_sewing_far", 0.20)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a1_04_upstairs"] is None
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a4_01_inside"] == ("amb_sewing_far", 0.18)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a4_04_arrive"] == ("amb_sewing_far", 0.18)
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-085 素材打磨第五轮自检：逐句表情 cue 扩面（86 → 127）+ 6 条高光语音（37 → 43）+ amb2 再扩面
# ===========================================================================
label lw_test_d085_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_OVERLAY_SCENES) == 15, len(LW_AUDIO_OVERLAY_SCENES)
    $ assert len(LW_AUDIO_OVERLAY_LABELS) == 96, len(LW_AUDIO_OVERLAY_LABELS)
    $ _n = ("v_lin_a304_afraid", "v_lin_a401_sign", "v_lin_a206_chalk", "v_xu_a303_back", "v_shen_a403_days", "v_wu_a301_umbrella")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())

    # —— 2. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「怕就对了。」她扯了扯嘴角，「我又不是铁打的。你也不是。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_afraid.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「牌子还是那块牌子。挂出去，是给外头的人看的。收回来，是给我自己看的。今天不挂了——不挂，也不代表以后用不着它。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a401_sign.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("她把线板翻了个面，接着绕：「比划粉好。划粉一擦就没了，灰线在那儿，你什么时候看，它都在那儿。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a206_chalk.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「回去吧。」他说，「我这儿又不是搬走。面还有，想吃就过来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a303_back.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「可上回你把话说到那个份上，姐回去也想了。姐再急，也不能替你把日子过了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_days.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「你近什么近。」老吴把伞往回推，「你比我还远一站。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_umbrella.mp3"
    $ lw_stop_voice()

    # —— 3. 逐句表情 cue：抽三条新 cue 验证换表情 ——
    $ lw_apply_scene_visual("a2_07")
    $ lw_visual_on_text("「我是说下了班，还有周末。」他把扳手放下，手背蹭了蹭额头，蹭出一道黑印，「以前还看你在堤上骑车、洗床单，现在窗帘一天拉到晚的。」")
    $ assert renpy.showing("xuye soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「可上回你把话说到那个份上，姐回去也想了。姐再急，也不能替你把日子过了。」")
    $ assert renpy.showing("shenqing warm")
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「后门的。晚上你走的时候从后门锁，不用绕到前头来。」她把钥匙放在台面上，推到你手边，「下周一，九点。迟到了扣工钱。」")
    $ assert renpy.showing("linxiulan soft")

    # —— 4. amb2 再扩面：2-09 裁缝铺 / 3-02 call3 / 4-02 炒粉摊 / 4-05 起段 / 4-03 场景级 ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a2_09")
    $ lw_sync_scene_audio("a2_09")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a2_09_w_c")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@209wc", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a2_09_tail")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_audio_on_label("ink_a3_02_call3")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@302c3", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a3_02_call4")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a4_02_b_stall")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@402stall", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_02_b_tail")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a4_05_scene_start")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@405start", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_05_a_start")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_03")
    $ lw_sync_scene_audio("a4_03")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@403", renpy.music.get_playing(channel="amb2"))
    $ lw_stop_all_audio()
    return


testcase lw_t70_d085_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d085_start")
    pause 1.0
    screenshot "149-t70-d085-polish"



# ===========================================================================
# D-086 素材打磨第六轮自检：逐句表情 cue 补第一二幕（127 → 139）+ 6 条第四幕高光语音（43 → 49）+ amb2 扩面（68 → 81）+ 章节卡副标去「（试读）」
# ===========================================================================
label lw_test_d086_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_OVERLAY_SCENES) == 15, len(LW_AUDIO_OVERLAY_SCENES)
    $ assert len(LW_AUDIO_OVERLAY_LABELS) == 96, len(LW_AUDIO_OVERLAY_LABELS)
    $ _n = ("v_shen_a403_nosheet", "v_shen_a403_waitmsg", "v_xu_a402_explain", "v_xu_a402_always", "v_lin_a401_sun", "v_lin_a404_come")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_06_street"] == ("amb_alley_voices", 0.16)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_06_dike"] is None
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a4_07_e0_common"] is None

    # —— 2. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「行。先不贴。」她说得很干脆，说完又停了停，像在习惯这三个字，「姐拿回去，收抽屉里。哪天你想贴了，跟姐说。你不说，姐不贴。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_nosheet.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「……成。」她点头，点得很慢，「姐等你消息。你不发，姐就不来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_waitmsg.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「我不问你在干嘛，也不问你这天过得怎么样。你就发一个字。我回一个字。证明一下今天这人还在，就行。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_explain.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「我这边反正每天都在。你哪天想起来了，发个‘在’就行。隔三天五天，都没事。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_always.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「你要是不想说话，就不说。坐着看外头也行。门口那点太阳，一会儿就晒到台阶上了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a401_sun.mp3"
    $ lw_stop_voice()
    $ lw_voice_on_text("「别跟我说你会好好干。」她弯腰把纸箱往边上挪，「来就是了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_come.mp3"
    $ lw_stop_voice()

    # —— 3. 逐句表情 cue：抽五条新 cue 验证换表情 ——
    $ lw_apply_scene_visual("a1_02")
    $ lw_visual_on_text("「今天那小孩来了？」")
    $ assert renpy.showing("laowu soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a1_04")
    $ lw_visual_on_text("「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」")
    $ assert renpy.showing("xuye smile")
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_text("「你自己改过？」")
    $ assert renpy.showing("linxiulan stern")
    $ lw_visual_on_text("「本来就是好的，」她把卷尺往脖子上一挂，「是你自己剪歪了。」")
    $ assert renpy.showing("linxiulan soft")

    # —— 4. amb2 扩面：3-06 街上与收尾 / 4-06 收尾巷口 / 4-07 结局 ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_06")
    $ lw_sync_scene_audio("a3_06")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a3_06_street")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@306street", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a3_06_dike")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_audio_on_label("ink_a3_06_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@306tail", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_06")
    $ lw_sync_scene_audio("a4_06")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a4_06_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@406tail", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a4_07")
    $ lw_sync_scene_audio("a4_07")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a4_07_e_b1")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@407b1", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_07_e_c1")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@407c1", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_07_e_c2")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"]
    $ lw_audio_on_label("ink_a4_07_e0_b")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@407e0b", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_07_e0_c")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_sewing_far"], ("amb2@407e0c", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a4_07_e0_common")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_stop_all_audio()
    return


testcase lw_t71_d086_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d086_start")
    pause 1.0
    screenshot "150-t71-d086-polish"

# ===========================================================================
# D-087 素材打磨第七轮自检：逐句表情 cue 补三四幕（139 → 153）+ 6 条第一二幕高光语音（49 → 55）+ amb2 扩面（9/81 → 15/96）
# ===========================================================================
label lw_test_d087_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_OVERLAY_SCENES) == 15, len(LW_AUDIO_OVERLAY_SCENES)
    $ assert len(LW_AUDIO_OVERLAY_LABELS) == 96, len(LW_AUDIO_OVERLAY_LABELS)
    $ _n = ("v_shen_a106_plan", "v_shen_a106_tick", "v_shen_a205_notalk", "v_xu_a207_cat", "v_xu_a207_curtain", "v_shen_a208_notlazy")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_SCENES.values())
    $ assert all((v is None) or renpy.loadable(LW_AUDIO_DRAFT_FILES[v[0]]) for v in LW_AUDIO_OVERLAY_LABELS.values())
    $ assert LW_AUDIO_OVERLAY_SCENES["a1_01"] == ("amb_alley_voices", 0.10)
    $ assert LW_AUDIO_OVERLAY_SCENES["s_1_03"] == ("amb_alley_voices", 0.08)
    $ assert LW_AUDIO_OVERLAY_SCENES["a2_01"] == ("amb_alley_voices", 0.08)
    $ assert LW_AUDIO_OVERLAY_SCENES["a2_03"] == ("amb_alley_voices", 0.10)
    $ assert LW_AUDIO_OVERLAY_SCENES["a2_05"] == ("amb_alley_voices", 0.10)
    $ assert LW_AUDIO_OVERLAY_SCENES["a3_07"] == ("amb_alley_voices", 0.10)
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a1_01_look_river"] is None
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_05_on_dike"] is None
    $ assert LW_AUDIO_OVERLAY_LABELS["ink_a3_04_c_knock"] == ("amb_eaves_drip", 0.16)

    # —— 2. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐想了好几天。」她的声音低下来，拿手把碎发别到耳后，「你听姐说。不用一下子全做到。你按表来，一条一条打勾，别的都不用想。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a106_plan.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「冰箱里那张表，姐回头贴一张。」她站在门口说，一手扶着门，「跟你包里那张一样的。姐也打勾。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a106_tick.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("她拿起筷子，又放下。看了你一会儿，声音放低了：「那……先吃饭。今天不说这个。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a205_notalk.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「它也不急。」他笑了一声，嘴角露出一点虎牙，「咱俩谁也不问谁。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a207_cat.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我是说下了班，还有周末。」他把扳手放下，手背蹭了蹭额头，蹭出一道黑印，「以前还看你在堤上骑车、洗床单，现在窗帘一天拉到晚的。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a207_curtain.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("她没有看你的反应，低着头，看着自己的手：「你不是懒。你是怕姐。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a208_notlazy.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 3. 逐句表情 cue：抽三条新 cue 验证换表情 ——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」")
    $ assert renpy.showing("laowu firm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a3_05")
    $ lw_visual_on_text("「知道。」他走了两步才接话，「吵了一架。后来谁也不提了。」")
    $ assert renpy.showing("xuye tired")
    $ lw_apply_scene_visual("a3_08")
    $ lw_visual_on_text("「我年轻的时候，也在这堤上坐到半夜过。」她捧着缸子，看着前头，没有往下解释，「坐吧。我不催你。」")
    $ assert renpy.showing("linxiulan soft")

    # —— 4. amb2 扩面：1-01 / 1-03 / 2-01 / 2-03 / 2-05 / 3-04 / 3-05 / 3-07 ——
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a1_01")
    $ lw_sync_scene_audio("a1_01")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@101", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a1_01_scene_start")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_audio_on_label("ink_a1_01_walk_dike")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_audio_on_label("ink_a1_01_look_river")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a1_01_look_people")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"]
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("s_1_03")
    $ lw_sync_scene_audio("s_1_03")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@103", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_sample_scene_scene_end")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a2_01")
    $ lw_sync_scene_audio("a2_01")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@201", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a2_01_tail")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a2_03")
    $ lw_sync_scene_audio("a2_03")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@203", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a2_05")
    $ lw_sync_scene_audio("a2_05")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@205", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a2_05_b_kitchen")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a2_05_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@205tail", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_04")
    $ lw_sync_scene_audio("a3_04")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a3_04_day_one")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@304day1", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a3_04_c_knock")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_eaves_drip"], ("amb2@304knock", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_05")
    $ lw_sync_scene_audio("a3_05")
    $ assert not renpy.music.get_playing(channel="amb2")
    $ lw_audio_on_label("ink_a3_05_alley")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@305alley", renpy.music.get_playing(channel="amb2"))
    $ lw_audio_on_label("ink_a3_05_on_dike")
    $ assert not renpy.music.get_playing(channel="amb2") and store.lw_current_amb2_key == ""
    $ lw_audio_on_label("ink_a3_05_tail")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@305tail", renpy.music.get_playing(channel="amb2"))
    $ lw_test_audio_reset()
    $ lw_apply_scene_visual("a3_07")
    $ lw_sync_scene_audio("a3_07")
    $ assert renpy.music.get_playing(channel="amb2") == LW_AUDIO_DRAFT_FILES["amb_alley_voices"], ("amb2@307", renpy.music.get_playing(channel="amb2"))
    $ lw_stop_all_audio()
    return


testcase lw_t72_d087_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d087_start")
    pause 1.0
    screenshot "151-t72-d087-polish"


# ===========================================================================
# D-088 素材打磨第八轮自检：6 张专属背景 + 6 段微动 / 3 张新立绘表情 + 12 条 cue / 6 条新语音
# ===========================================================================
label lw_test_d088_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_VISUAL_BG) == 36, len(LW_VISUAL_BG)
    $ assert len(set(LW_VISUAL_BG.values())) == 32, len(set(LW_VISUAL_BG.values()))
    $ assert all(renpy.loadable("images/bg/" + n + ".png") for n in ("bg_12_lane_market", "bg_13_mudflat_dusk", "bg_08e_tailor_afternoon", "bg_09b_sister_home_noon", "bg_04c_room_autumn", "bg_11f_dike_evening"))
    $ assert all(renpy.loadable("video/" + n + "_loop.webm") for n in ("bg12_lane_market", "bg13_mudflat_dusk", "bg08e_tailor_afternoon", "bg09b_sister_home_noon", "bg04c_room_autumn", "bg11f_dike_evening"))
    $ assert all(renpy.loadable("images/chars/" + n + ".png") for n in ("ch_shenqing_tired", "ch_xuye_smile", "ch_linxiulan_smile"))
    $ _n = ("v_wu_a301_earlysleep", "v_wu_a301_cup", "v_xu_a305_stay", "v_xu_a305_oranges", "v_lin_a404_key", "v_shen_a405_light")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 场景专属背景切换（6 张新背景 + 1-01 换景）——
    $ lw_apply_scene_visual("a1_01")
    $ lw_visual_on_label("ink_a1_01_scene_start")
    $ assert renpy.showing("bg_room_morning"), [b for b in ("bg_room_morning", "bg_dike_morning") if renpy.showing(b)]
    "（D-088 自检 1：1-01 出租屋晨）"
    $ lw_visual_on_label("ink_a1_01_walk_dike")
    $ assert renpy.showing("bg_dike_morning")
    $ lw_visual_on_label("ink_a1_01_walk_lane")
    $ assert renpy.showing("bg_lane_market")
    "（D-088 自检 2：1-01 堤下街·早市）"
    $ lw_visual_on_label("ink_a1_01_dike_mark")
    $ assert renpy.showing("bg_dike_morning")
    $ lw_apply_scene_visual("a1_07")
    $ assert renpy.showing("bg_mudflat_dusk")
    "（D-088 自检 3：1-07 澜江滩涂·傍晚）"
    $ lw_apply_scene_visual("a2_02")
    $ assert renpy.showing("bg_tailor_afternoon")
    $ lw_apply_scene_visual("a2_06")
    $ assert renpy.showing("bg_tailor_afternoon_july")
    "（D-088 自检 4：2-06 秀兰裁缝铺·午后）"
    $ lw_apply_scene_visual("a3_07")
    $ assert renpy.showing("bg_sister_home_noon")
    "（D-088 自检 5：3-07 姐姐家·近午）"
    $ lw_apply_scene_visual("a4_03")
    $ assert renpy.showing("bg_room_autumn")
    "（D-088 自检 6：4-03 单间·初秋）"
    $ lw_apply_scene_visual("a4_08")
    $ lw_visual_on_label("ink_a4_08_scene_start")
    $ assert renpy.showing("bg_dike_evening")
    "（D-088 自检 7：4-08 安澜堤·秋日傍晚）"

    # —— 3. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("老吴看看你，又看看雨，最后没再争。他撑着伞下了台阶，走出去几步，回头喊：「门关严。水再涨就都别管了，人先回去！」走了几步，又补了一句，「你那脸色，回去早点睡。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_earlysleep.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「哟。」老吴抬头看了一眼，笑了，「这个你也惦记着。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_cup.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「行。」他说，「上回你说不想再那样待下去的时候，我就想过，你不一定肯走。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a305_stay.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("许野在巷口停下，把塑料袋递给你：「橘子拿着。水也带上。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a305_oranges.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「后门的。晚上你走的时候从后门锁，不用绕到前头来。」她把钥匙放在台面上，推到你手边，「下周一，九点。迟到了扣工钱。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_key.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我站一会儿。看灯亮了再走。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a405_light.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 新立绘表情 cue：抽 7 条验证（xuye smile / linxiulan smile / shenqing tired）——
    $ lw_apply_scene_visual("a1_04")
    $ lw_visual_on_text("「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」")
    $ assert renpy.showing("xuye smile"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_text("许野笑了，露出一颗虎牙。")
    $ assert renpy.showing("xuye smile")
    $ lw_visual_on_text("有一天，许野忽然说：「十月太赶了。过完年再走也一样。」")
    $ assert renpy.showing("xuye tired")
    $ lw_apply_scene_visual("a2_06")
    $ lw_visual_on_text("「好什么好。」林秀兰笑了一声，眼角的皱纹挤在一起，「就那么过。」")
    $ assert renpy.showing("linxiulan smile"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("你问她往后打算做什么。她拿胶带把纸箱封上，说：「歇着。睡到自然醒。这些年每天早上六点醒，醒了就睡不着，总觉得铺子门没开。往后不用了。」她说完，自己先笑了一下。")
    $ assert renpy.showing("linxiulan smile")
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("「你早说啊。」她说。声音不大，像是一下子没力气了，「你早跟姐说一句没做到，姐还能吃了你？你非要这么一格一格地糊弄姐。」")
    $ assert renpy.showing("shenqing tired"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「姐这周也累。」她说，「到你这门口，姐本来没想说这个。以前姐总觉着，得先把你这头按住了，心里才有底。你要是不好，姐就像哪儿做错了一样。」")
    $ assert renpy.showing("shenqing tired")
    $ lw_stop_all_audio()
    return


testcase lw_t73_d088_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d088_start")
    pause 1.0
    $ assert renpy.showing("bg_room_morning")
    screenshot "152-t73-d088-bg-room-morning"
    advance
    pause 0.3
    $ assert renpy.showing("bg_lane_market")
    screenshot "153-t73-d088-bg-lane-market"
    advance
    pause 0.3
    $ assert renpy.showing("bg_mudflat_dusk")
    screenshot "154-t73-d088-bg-mudflat-dusk"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_afternoon_july")
    screenshot "155-t73-d088-bg-tailor-afternoon"
    advance
    pause 0.3
    $ assert renpy.showing("bg_sister_home_noon")
    screenshot "156-t73-d088-bg-sister-home-noon"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_autumn")
    screenshot "157-t73-d088-bg-room-autumn"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_evening")
    screenshot "158-t73-d088-bg-dike-evening"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-089 素材打磨第九轮自检：6 张专属背景 + 6 段微动 / 2 张新立绘表情 + 10 条新 cue / 6 条新语音
# ===========================================================================
label lw_test_d089_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_VISUAL_BG) == 36, len(LW_VISUAL_BG)
    $ assert len(set(LW_VISUAL_BG.values())) == 32, len(set(LW_VISUAL_BG.values()))
    $ assert all(renpy.loadable("images/bg/" + n + ".png") for n in ("bg_08f_tailor_morning", "bg_09c_sister_sunday", "bg_09d_sister_feast", "bg_05e_courtyard_night", "bg_04d_room_august", "bg_11g_dike_october"))
    $ assert all(renpy.loadable("video/" + n + "_loop.webm") for n in ("bg08f_tailor_morning", "bg09c_sister_sunday", "bg09d_sister_feast", "bg05e_courtyard_night", "bg04d_room_august", "bg11g_dike_october"))
    $ assert all(renpy.loadable("images/chars/" + n + ".png") for n in ("ch_shenqing_smile", "ch_laowu_smile"))
    $ _n = ("v_lin_a206_curtain", "v_lin_a206_bench", "v_lin_a304_doorwatch", "v_lin_a407_hem", "v_wu_a301_meals", "v_xu_a407_newyear")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 场景专属背景切换（6 张新背景，打散旧图复用）——
    $ lw_apply_scene_visual("a1_05")
    $ assert renpy.showing("bg_tailor_morning"), [b for b in ("bg_tailor_morning", "bg_tailor_workbench") if renpy.showing(b)]
    "（D-089 自检 1：1-05 秀兰裁缝铺·上午）"
    $ lw_apply_scene_visual("a1_06")
    $ assert renpy.showing("bg_sister_sunday")
    "（D-089 自检 2：1-06 姐姐家·周日饭桌）"
    $ lw_apply_scene_visual("a2_05")
    $ assert renpy.showing("bg_sister_feast")
    "（D-089 自检 3：2-05 姐姐家·七月初家宴）"
    $ lw_apply_scene_visual("a2_07")
    $ assert renpy.showing("bg_courtyard_night")
    "（D-089 自检 4：2-07 洪闸巷 7 号楼门口天井·凌晨）"
    $ lw_apply_scene_visual("a3_09")
    $ assert renpy.showing("bg_room_august")
    "（D-089 自检 5：3-09 单间·八月白天）"
    $ lw_apply_scene_visual("a4_06")
    $ lw_visual_on_label("ink_a4_06_scene_start")
    $ assert renpy.showing("bg_dike_october")
    "（D-089 自检 6：4-06 安澜堤·十月初水尺与桂花树）"

    # —— 3. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「后来有一天，我掀开窗帘看了一眼，巷子里有人出摊，有人买菜。我就想，再待下去，人要发霉了。第二天，我把这扇门开了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a206_curtain.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("走到巷口，她在身后说了一句：「下回来，不用挑有活的时候。来坐也行。铺子里别的没有，板凳有。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a206_bench.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我也有躺在床上起不来的时候。这三天牌挂着，你就当我也歇了三天。歇够了我自己会开门。不用你替我看门。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_doorwatch.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「穿坏了拿回来换。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a407_hem.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("老吴在雨里乐了：「管。管你两顿。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_meals.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「那个，我可能过年再走。过完年再说。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a407_newyear.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 新立绘表情与新增 cue（laowu smile / shenqing smile 等 10 条）——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("「哟。」老吴抬头看了一眼，笑了，「这个你也惦记着。」")
    $ assert renpy.showing("laowu smile") and not renpy.showing("laowu soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("老吴在雨里乐了：「管。管你两顿。」")
    $ assert renpy.showing("laowu smile")
    $ lw_apply_scene_visual("a1_06")
    $ lw_visual_on_text("姐姐在旁边看着，笑着叹了口气，声音轻快了些：「看，苗苗都比你上心。」")
    $ assert renpy.showing("shenqing smile"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「什么叫还是那样？」姐姐把声音放轻了一点，「你姐不是外人。是药没调，还是让你接着吃？」")
    $ assert renpy.showing("shenqing worried")
    $ lw_apply_scene_visual("a2_05")
    $ lw_visual_on_text("姐姐的眼睛一下子亮了。她低头给你碗里又夹了一块排骨，筷子顿了一下，才笑着说：「我就说吧。每天按表来，哪有不好的道理。」")
    $ assert renpy.showing("shenqing smile")
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("你伸手接过袋子。帆布洗得发软，太阳味从袋口透出来。你说：「谢谢姐。」她笑了一下，眼角的细纹挤在一起。")
    $ assert renpy.showing("shenqing smile")
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_c1")
    $ lw_visual_on_text("「头我不留了，台子给你留三个月。能不能干下去，看你自己。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_text("「这筐大的分得不对。」")
    $ assert renpy.showing("linxiulan stern")
    $ lw_visual_on_label("ink_a4_07_e_c2")
    $ lw_visual_on_text("「穿坏了拿回来换。」")
    $ assert renpy.showing("linxiulan soft")
    $ lw_visual_on_label("ink_a4_07_e_b2")
    $ assert renpy.showing("xuye tired")
    $ lw_visual_on_text("「那个，我可能过年再走。过完年再说。」")
    $ assert renpy.showing("xuye tired")
    $ lw_visual_on_label("ink_a4_07_e_a1")
    $ lw_visual_on_text("「菜在冰箱。你要是今天不想做饭，就点外卖，别饿着。」")
    $ assert renpy.showing("shenqing warm")

    # —— 5. 两张新表情立绘展示（截屏用）——
    $ lw_apply_scene_visual("a1_06")
    $ lw_show_sprite("shenqing smile")
    "（D-089 自检 7：沈青·真心的笑）"
    $ renpy.scene()
    $ renpy.show("bg_library_reading")
    $ lw_show_sprite("laowu smile")
    "（D-089 自检 8：老吴·乐了笑开）"
    $ lw_stop_all_audio()
    return


testcase lw_t74_d089_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d089_start")
    pause 1.0
    $ assert renpy.showing("bg_tailor_morning")
    screenshot "159-t74-d089-bg-tailor-morning"
    advance
    pause 0.3
    $ assert renpy.showing("bg_sister_sunday")
    screenshot "160-t74-d089-bg-sister-sunday"
    advance
    pause 0.3
    $ assert renpy.showing("bg_sister_feast")
    screenshot "161-t74-d089-bg-sister-feast"
    advance
    pause 0.3
    $ assert renpy.showing("bg_courtyard_night")
    screenshot "162-t74-d089-bg-courtyard-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_august")
    screenshot "163-t74-d089-bg-room-august"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_october")
    screenshot "164-t74-d089-bg-dike-october"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing smile")
    screenshot "165-t74-d089-shenqing-smile"
    advance
    pause 0.3
    $ assert renpy.showing("laowu smile")
    screenshot "166-t74-d089-laowu-smile"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True

# ===========================================================================
# D-090 素材打磨第十轮自检：6 张专属背景 + 6 段微动 / 17 条新表情 cue / 6 条新语音
# ===========================================================================
label lw_test_d090_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_VISUAL_BG) == 36, len(LW_VISUAL_BG)
    $ assert len(set(LW_VISUAL_BG.values())) == 32, len(set(LW_VISUAL_BG.values()))
    $ assert all(renpy.loadable("images/bg/" + n + ".png") for n in ("bg_08g_tailor_closed_autumn", "bg_08h_tailor_halfopen", "bg_08i_tailor_summer", "bg_09e_sister_home_summer", "bg_11h_dike_late_autumn", "bg_04e_room_winter"))
    $ assert all(renpy.loadable("video/" + n + "_loop.webm") for n in ("bg08g_tailor_closed_autumn", "bg08h_tailor_halfopen", "bg08i_tailor_summer", "bg09e_sister_home_summer", "bg11h_dike_late_autumn", "bg04e_room_winter"))
    $ _n = ("v_lin_a209_buttons", "v_lin_a304_halfday", "v_lin_a304_tired", "v_shen_a209_soup", "v_xu_a209_spiral", "v_lin_a401_door")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 场景专属背景接入（6 张新背景，替换旧图复用点）——
    $ lw_apply_scene_visual("a2_09")
    $ lw_visual_on_label("ink_a2_09_w_a")
    $ assert renpy.showing("bg_sister_home_summer") and renpy.showing("shenqing warm")
    "（D-090 自检 1：2-09 姐姐家·夏末周六中午）"
    $ lw_visual_on_label("ink_a2_09_w_c")
    $ assert renpy.showing("bg_tailor_summer") and renpy.showing("linxiulan calm")
    "（D-090 自检 2：2-09 秀兰裁缝铺·夏末午后）"
    $ lw_apply_scene_visual("a3_04")
    $ assert renpy.showing("bg_tailor_closed_autumn") and not renpy.showing("linxiulan")
    $ lw_visual_on_label("ink_a3_04_c_knock_0")
    $ assert renpy.showing("bg_tailor_closed_autumn")
    $ lw_visual_on_label("ink_a3_04_c_knock_1")
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan soft")
    "（D-090 自检 3：3-04 秀兰裁缝铺·初秋卷帘门半开）"
    $ lw_apply_scene_visual("a4_01")
    $ lw_visual_on_label("ink_a4_01_inside")
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan calm")
    "（D-090 自检 4：4-01 木牌·店内半拉卷帘门）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_b2")
    $ assert renpy.showing("bg_room_winter") and renpy.showing("xuye tired")
    "（D-090 自检 5：4-07 E-B2 单间·秋末窗帘拉着）"
    $ lw_visual_on_label("ink_a4_07_e0_common")
    $ assert renpy.showing("bg_dike_late_autumn")
    "（D-090 自检 6：4-07 E-0 安澜堤·十月底落桂花）"

    # —— 3. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「下周三进一批新扣子，」她拔了电熨斗的插头，「你要是有空，来帮我点点数。没空也没事。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a209_buttons.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我三十多岁那年，也在屋里坐了两个月。」她慢慢地说，「后来我就想，能不能开半天是一半天。开得了就开，开不了，就挂那块牌子。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_halfday.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「没事。就是腰疼。歇两天。」她抬手掩了一下嘴，像打了个呵欠，「你回吧。我这儿没事。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_tired.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("走的时候，姐姐追到楼道口，往你手里塞了一只保鲜盒，里头是大半锅剩汤：「下礼拜再来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a209_soup.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「螺蛳我会炒。」他想了想，「别的就不会了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a209_spiral.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「站在外头做什么。」林秀兰的声音从半拉的卷帘门底下传出来，哑的，像砂纸轻轻蹭过木头，「进来。门别往上推了，就这么开着。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a401_door.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 新增表情 cue 抽检（林秀兰 / 沈青 / 许野 / 老吴）——
    $ lw_apply_scene_visual("a2_09")
    $ lw_visual_on_text("缝纫机响了一阵，停了。她端起搪瓷缸子喝了口水，从袋子底下翻出一颗掉了漆的铜扣，托在手心里看了看：「这个还结实。擦擦还能用。」")
    $ assert renpy.showing("linxiulan soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("姐姐笑了一声：「怎么你小姨分到最小的一只。」")
    $ assert renpy.showing("shenqing smile")
    $ lw_visual_on_text("「行啊。」他凑过来看了一眼，笑出虎牙，「比我会挑。」")
    $ assert renpy.showing("xuye smile")
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("「哦——好，好。」老吴点了点头，伸手跟许野握了一下，握完了才发现自己手上是湿的，「那这袋放这儿。放这儿。」")
    $ assert renpy.showing("laowu soft")
    $ lw_visual_on_text("老吴看了看表，又看了看外头的雨：「我得回去一趟。老伴儿一个人在家，腿脚不利索。」")
    $ assert renpy.showing("laowu tired")
    $ lw_visual_on_text("「楼上的活，轮不到你。」老吴摆摆手。")
    $ assert renpy.showing("laowu stern")
    $ lw_apply_scene_visual("a3_04")
    $ lw_visual_on_label("ink_a3_04_c_knock_1")
    $ lw_visual_on_text("「站在外头做什么。」林秀兰的声音从半拉的卷帘门底下传出来，哑的，像砂纸轻轻蹭过木头，「进来。门别往上推了，就这么开着。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_apply_scene_visual("a4_01")
    $ lw_visual_on_text("「明天我还开。」她把缝纫机的针收好，盖上那块旧布，「你来不来都成。来了就分这一筐。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_c2")
    $ lw_visual_on_text("林秀兰也没多问省城在哪儿、工作做什么、一个月多少钱。她只在你转身的时候说了一句：“到了那边，租个能晒到太阳的屋子。”")
    $ assert renpy.showing("linxiulan soft")

    # —— 5. 新表情截图展示（xuye smile / laowu tired）——
    $ lw_apply_scene_visual("a1_04")
    $ lw_show_sprite("xuye smile")
    "（D-090 自检 7：许野·笑出虎牙）"
    $ renpy.scene()
    $ renpy.show("bg_library_reading")
    $ lw_show_sprite("laowu tired")
    "（D-090 自检 8：老吴·疲惫）"
    $ lw_stop_all_audio()
    return


testcase lw_t75_d090_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d090_start")
    pause 1.0
    $ assert renpy.showing("bg_sister_home_summer")
    screenshot "167-t75-d090-bg-sister-home-summer"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_summer")
    screenshot "168-t75-d090-bg-tailor-summer"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan soft")
    screenshot "169-t75-d090-bg-tailor-halfopen"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_halfopen") and renpy.showing("linxiulan calm")
    screenshot "170-t75-d090-bg-a401-halfopen"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_winter") and renpy.showing("xuye tired")
    screenshot "171-t75-d090-bg-room-winter"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_late_autumn")
    screenshot "172-t75-d090-bg-dike-late-autumn"
    advance
    pause 0.3
    $ assert renpy.showing("xuye smile")
    screenshot "173-t75-d090-xuye-smile"
    advance
    pause 0.3
    $ assert renpy.showing("laowu tired")
    screenshot "174-t75-d090-laowu-tired"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-091 素材打磨第十一轮自检：2 张新立绘表情（林秀兰 tired / 许野 worried）/ 11 条新表情 cue / 6 条新语音
# ===========================================================================
label lw_test_d091_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert renpy.loadable("images/chars/ch_linxiulan_tired.png")
    $ assert renpy.loadable("images/chars/ch_xuye_worried.png")
    $ _n = ("v_lin_a401_rested", "v_lin_a404_shop", "v_shen_a106_nottable", "v_xu_a207_notcurtain", "v_xu_a402_guard", "v_xu_a402_dark")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 新立绘表情定义可显示 ——
    $ lw_apply_scene_visual("a4_01")
    $ lw_show_sprite("linxiulan tired")
    $ assert renpy.showing("linxiulan tired")
    "（D-091 自检 1：林秀兰·疲惫但撑着）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_show_sprite("xuye worried")
    $ assert renpy.showing("xuye worried")
    "（D-091 自检 2：许野·局促担心）"

    # —— 3. 改指：新表情挂到 5 条台词原文 ——
    $ lw_visual_on_text("「开了四天了。」林秀兰把热水瓶搁回脚边，「那天歇够了，就把门拉起来了。头一天只开了半个上午。坐不住，腰跟断了似的。」")
    $ assert renpy.showing("linxiulan tired"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「铺子盘了，我正好歇歇。你也别把这事想得多大。」")
    $ assert renpy.showing("linxiulan tired")
    $ lw_visual_on_text("「哦，我不是说窗帘。就是随口一问。」他低下头，继续拧螺丝，「你别往心里去。」")
    $ assert renpy.showing("xuye worried"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「我不是要查你岗。」他补了一句，声音放轻，「就是……有个动静。」")
    $ assert renpy.showing("xuye worried")
    $ lw_visual_on_text("「那什么。」他顿了顿，像是想说什么，末了只说，「回去路上慢点。巷口那盏路灯坏了几天了，黑。」")
    $ assert renpy.showing("xuye worried")

    # —— 4. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「开了四天了。」林秀兰把热水瓶搁回脚边，「那天歇够了，就把门拉起来了。头一天只开了半个上午。坐不住，腰跟断了似的。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a401_rested.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「铺子盘了，我正好歇歇。你也别把这事想得多大。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_shop.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐不是非要你按这个来。」她过了一会儿才说，声音低下去，「姐就是……总得干点什么。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a106_nottable.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「哦，我不是说窗帘。就是随口一问。」他低下头，继续拧螺丝，「你别往心里去。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a207_notcurtain.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我不是要查你岗。」他补了一句，声音放轻，「就是……有个动静。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_guard.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「那什么。」他顿了顿，像是想说什么，末了只说，「回去路上慢点。巷口那盏路灯坏了几天了，黑。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_dark.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 5. 11 条新表情 cue 抽检 ——
    $ lw_apply_scene_visual("a1_01")
    $ lw_visual_on_text("八点五十，你到了图书馆老馆门口。老吴已经开了门，正一手端着搪瓷杯，一手拧阅览室的灯。")
    $ assert renpy.showing("laowu calm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("雨下得密，台阶底下很快积了一片。老吴在门口站住，摸了摸口袋，又往馆里看。")
    $ assert renpy.showing("laowu calm")
    $ lw_apply_scene_visual("a3_02")
    $ lw_visual_on_text("「就一趟？」姐姐那边顿了顿，「行。你听姐说：走堤下街，别走堤上。水边一步都别去。」")
    $ assert renpy.showing("shenqing firm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「……姐先坐一会儿。你先别说话。」")
    $ assert renpy.showing("shenqing tired")
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「老样子。两份，一份多放辣。」许野回头看你，「你那份，辣少点？」")
    $ assert renpy.showing("xuye calm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a2_07")
    $ lw_visual_on_text("许野头也没抬：「吵着你了？」")
    $ assert renpy.showing("xuye calm")
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("秀兰裁缝铺门口也垒了沙袋。卷帘门拉到一半，林秀兰在里头，把一捆一捆的布往高架子的最上层码。她听见脚步声，也没回头：「看什么。你的书搬完了？」")
    $ assert renpy.showing("linxiulan stern"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("你说了句“谢谢林师傅”。林秀兰摆摆手，没抬头：「谢什么。干活吧，东家还等着呢。」语气跟平常一样，像刚才那句话只是顺嘴。")
    $ assert renpy.showing("linxiulan stern")
    $ lw_apply_scene_visual("a2_02")
    $ lw_visual_on_text("「哑了？」林秀兰等了一会儿，见你还是没吭声，把老花镜摘下来擦了擦，「行。回去想想。想好了再说。」")
    $ assert renpy.showing("linxiulan stern")

    # —— 6. 新表情截图展示（4 种新表情 + 2 条新 cue 驱动）——
    $ lw_apply_scene_visual("a1_01")
    $ lw_show_sprite("laowu calm")
    "（D-091 自检 3：老吴·平静）"
    $ lw_apply_scene_visual("a3_02")
    $ lw_show_sprite("shenqing firm")
    "（D-091 自检 4：沈青·坚持）"
    $ lw_show_sprite("shenqing tired")
    "（D-091 自检 5：沈青·累）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_show_sprite("xuye calm")
    "（D-091 自检 6：许野·平静）"
    $ lw_apply_scene_visual("a3_01")
    $ lw_show_sprite("linxiulan stern")
    "（D-091 自检 7：林秀兰·严肃）"
    $ lw_apply_scene_visual("a4_01")
    $ lw_visual_on_text("「铺子盘了，我正好歇歇。你也别把这事想得多大。」")
    $ assert renpy.showing("linxiulan tired")
    "（D-091 自检 8：cue 驱动的林秀兰 tired）"
    $ lw_stop_all_audio()
    return


testcase lw_t76_d091_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d091_start")
    pause 1.0
    $ assert renpy.showing("linxiulan tired")
    screenshot "175-t76-d091-linxiulan-tired"
    advance
    pause 0.3
    $ assert renpy.showing("xuye worried")
    screenshot "176-t76-d091-xuye-worried"
    advance
    pause 0.3
    $ assert renpy.showing("laowu calm")
    screenshot "177-t76-d091-laowu-calm"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing firm")
    screenshot "178-t76-d091-shenqing-firm"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing tired")
    screenshot "179-t76-d091-shenqing-tired"
    advance
    pause 0.3
    $ assert renpy.showing("xuye calm")
    screenshot "180-t76-d091-xuye-calm"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan stern")
    screenshot "181-t76-d091-linxiulan-stern"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan tired")
    screenshot "182-t76-d091-cue-linxiulan-tired"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True

# ===========================================================================
# D-092 素材打磨第十二轮自检：6 张新背景 + 2 张新立绘表情 / 11 条新表情 cue（+1 改指）/ 6 条新语音
# ===========================================================================
label lw_test_d092_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ _bg = ("bg_02c_library_rain", "bg_04f_room_overcast", "bg_05f_alley_stall_night", "bg_08j_tailor_dryclean", "bg_08k_tailor_halfempty", "bg_11i_dike_steps_night")
    $ assert all(renpy.loadable("images/bg/" + n + ".png") for n in _bg)
    $ _wm = ("bg02c_library_rain_loop", "bg04f_room_overcast_loop", "bg05f_alley_stall_night_loop", "bg08j_tailor_dryclean_loop", "bg08k_tailor_halfempty_loop", "bg11i_dike_steps_night_loop")
    $ assert all(renpy.loadable("video/" + n + ".webm") for n in _wm)
    $ assert renpy.loadable("images/chars/ch_laowu_worried.png")
    $ assert renpy.loadable("images/chars/ch_shenqing_hurt.png")
    $ _n = ("v_wu_a203_pale", "v_wu_a301_wife", "v_shen_a307_ask", "v_shen_a208_hoarse", "v_xu_a303_bed", "v_lin_a404_noshame")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 新背景按剧情节点切换（9 个节点 + 3-08 初始背景）——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_label("ink_a3_01_moving_books")
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu calm")
    $ lw_visual_on_label("ink_a3_01_books_with_xuye")
    $ assert renpy.showing("bg_library_rain") and renpy.showing("xuye calm")
    $ lw_apply_scene_visual("a3_02")
    $ lw_visual_on_label("ink_a3_02_call2")
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu calm")
    $ lw_visual_on_label("ink_a3_02_call2_after")
    $ assert renpy.showing("bg_library_rain") and not renpy.showing("laowu")
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye calm")
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_a1")
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a4_07_e_a2")
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a4_07_e0_a")
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    $ lw_visual_on_label("ink_a4_07_e_b1")
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye soft")
    $ lw_visual_on_label("ink_a4_07_e0_b")
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye soft")
    $ lw_visual_on_label("ink_a4_07_e_c1")
    $ assert renpy.showing("bg_tailor_halfempty") and renpy.showing("linxiulan soft")
    $ lw_visual_on_label("ink_a4_07_e0_c")
    $ assert renpy.showing("bg_tailor_halfempty") and renpy.showing("linxiulan soft")
    $ lw_visual_on_label("ink_a4_07_e_c2")
    $ assert renpy.showing("bg_tailor_dryclean") and renpy.showing("linxiulan calm")
    $ lw_apply_scene_visual("a3_08")
    $ assert renpy.showing("bg_dike_steps_night"), [b for b in ("bg_dike_steps_night",) if renpy.showing(b)]
    $ assert LW_VISUAL_BG["a3_08"] == "bg_dike_steps_night"

    # —— 3. 11 条新表情 cue + 1 条改指 ——
    $ _c = LW_VISUAL_TEXT_CUES
    $ assert _c["「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」"] == ("show", "laowu worried")
    $ assert _c["老吴看看你，又看看雨，最后没再争。他撑着伞下了台阶，走出去几步，回头喊：「门关严。水再涨就都别管了，人先回去！」走了几步，又补了一句，「你那脸色，回去早点睡。」"] == ("show", "laowu worried")
    $ assert _c["她的眼圈慢慢红了，别过脸去，拿手背按了一下眼角，才转回来。"] == ("show", "shenqing hurt")
    $ assert _c["「你怎么……」她的声音有点哑，「你怎么不早跟姐说。」"] == ("show", "shenqing hurt")
    $ assert _c["她抬起头看你，眼圈红着，硬挤出一点笑来，比哭还难看：「那你跟姐说，姐不怪你。真的。」"] == ("show", "shenqing hurt")
    $ assert _c["你说了“谢谢姐”。声音出来有点哑，自己都吓了一跳。姐侧过头看了你一眼，说：「跟我客气什么。」语气不怎么温柔，像在说一件早就定好的事。"] == ("show", "shenqing firm")
    $ assert _c["姐低头看了一眼，没推回来，只是往你这边又靠了半步。伞面晃了一下，雨水顺着伞骨甩出去，落在马路上。"] == ("show", "shenqing warm")
    $ assert _c["姐的嘴角松了一点。她“哦”了一声，像是把心口那块悬着的东西放下来了一半。可她的目光还在你脸上停着，看了两秒，又往你身后的屋子里看了一眼——看见床没叠，桌角搁着半杯水。"] == ("show", "shenqing warm")
    $ assert _c["他冲老王喊了一嗓子「加个蛋」，然后从筷筒里抽出两双一次性筷子。他掰筷子的时候很用力，“啪”一声，木刺扎了一下大拇指，他拿指甲掐掉，把两双筷子并齐，推到你面前。"] == ("show", "xuye soft")
    $ assert _c["「我跟你约个事。每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」"] == ("show", "xuye soft")
    $ assert _c["「我这儿有床。……你不回去也行。」"] == ("show", "xuye soft")
    $ assert _c["「我三十多岁那年，也在屋里坐了两个月。」她慢慢地说，「后来我就想，能不能开半天是一半天。开得了就开，开不了，就挂那块牌子。」"] == ("show", "linxiulan soft")
    $ lw_apply_scene_visual("a2_03")
    $ lw_visual_on_text("「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」")
    $ assert renpy.showing("laowu worried"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("她的眼圈慢慢红了，别过脸去，拿手背按了一下眼角，才转回来。")
    $ assert renpy.showing("shenqing hurt"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a2_08")
    $ lw_visual_on_text("她抬起头看你，眼圈红着，硬挤出一点笑来，比哭还难看：「那你跟姐说，姐不怪你。真的。」")
    $ assert renpy.showing("shenqing hurt"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("你说了“谢谢姐”。声音出来有点哑，自己都吓了一跳。姐侧过头看了你一眼，说：「跟我客气什么。」语气不怎么温柔，像在说一件早就定好的事。")
    $ assert renpy.showing("shenqing firm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("姐低头看了一眼，没推回来，只是往你这边又靠了半步。伞面晃了一下，雨水顺着伞骨甩出去，落在马路上。")
    $ assert renpy.showing("shenqing warm")
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("姐的嘴角松了一点。她“哦”了一声，像是把心口那块悬着的东西放下来了一半。可她的目光还在你脸上停着，看了两秒，又往你身后的屋子里看了一眼——看见床没叠，桌角搁着半杯水。")
    $ assert renpy.showing("shenqing warm")
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("他冲老王喊了一嗓子「加个蛋」，然后从筷筒里抽出两双一次性筷子。他掰筷子的时候很用力，“啪”一声，木刺扎了一下大拇指，他拿指甲掐掉，把两双筷子并齐，推到你面前。")
    $ assert renpy.showing("xuye soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「我跟你约个事。每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」")
    $ assert renpy.showing("xuye soft")
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_text("「我这儿有床。……你不回去也行。」")
    $ assert renpy.showing("xuye soft")
    $ lw_apply_scene_visual("a3_04")
    $ lw_visual_on_text("「我三十多岁那年，也在屋里坐了两个月。」她慢慢地说，「后来我就想，能不能开半天是一半天。开得了就开，开不了，就挂那块牌子。」")
    $ assert renpy.showing("linxiulan soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]

    # —— 4. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a203_pale.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("老吴看了看表，又看了看外头的雨：「我得回去一趟。老伴儿一个人在家，腿脚不利索。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_wife.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_ask.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「你怎么……」她的声音有点哑，「你怎么不早跟姐说。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a208_hoarse.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「我这儿有床。……你不回去也行。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a303_bed.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「不行就不行。这不丢人。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_noshame.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 5. 截图展示：6 张新背景 + 2 张新表情（由 label / 台词 cue 驱动）——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_label("ink_a3_01_moving_books")
    $ lw_show_sprite("laowu worried")
    "（D-092 自检 1：图书馆整理室·暴雨天 + 老吴担忧）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_a1")
    "（D-092 自检 2：单间·阴天白天（E-A））"
    $ lw_visual_on_label("ink_a4_07_e_b1")
    "（D-092 自检 3：巷口炒粉摊·秋夜（E-B））"
    $ lw_visual_on_label("ink_a4_07_e_c1")
    "（D-092 自检 4：裁缝铺·搬空后的工作台（E-C1））"
    $ lw_visual_on_label("ink_a4_07_e_c2")
    "（D-092 自检 5：裁缝铺门口·干洗店新招牌（E-C2））"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    "（D-092 自检 6：4-02 巷口炒粉摊）"
    $ lw_apply_scene_visual("a3_08")
    $ lw_visual_on_text("她的眼圈慢慢红了，别过脸去，拿手背按了一下眼角，才转回来。")
    $ assert renpy.showing("shenqing hurt")
    "（D-092 自检 7：安澜堤·水尺旁石阶夜 + 沈青 hurt）"
    $ lw_apply_scene_visual("a2_08")
    $ lw_visual_on_text("她抬起头看你，眼圈红着，硬挤出一点笑来，比哭还难看：「那你跟姐说，姐不怪你。真的。」")
    $ assert renpy.showing("shenqing hurt")
    "（D-092 自检 8：cue 改指 2-08 沈青 hurt + 单间·上午）"
    $ lw_stop_all_audio()
    return


testcase lw_t77_d092_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d092_start")
    pause 1.0
    $ assert renpy.showing("bg_library_rain") and renpy.showing("laowu worried")
    screenshot "183-t77-d092-bg-library-rain-laowu-worried"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_overcast") and renpy.showing("shenqing warm")
    screenshot "184-t77-d092-bg-room-overcast"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye soft")
    screenshot "185-t77-d092-bg-alley-stall-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_halfempty") and renpy.showing("linxiulan soft")
    screenshot "186-t77-d092-bg-tailor-halfempty"
    advance
    pause 0.3
    $ assert renpy.showing("bg_tailor_dryclean") and renpy.showing("linxiulan calm")
    screenshot "187-t77-d092-bg-tailor-dryclean"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_stall_night") and renpy.showing("xuye calm")
    screenshot "188-t77-d092-bg-a402-stall"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_steps_night") and renpy.showing("shenqing hurt")
    screenshot "189-t77-d092-bg-dike-steps-night-shenqing-hurt"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_morning_july") and renpy.showing("shenqing hurt")
    screenshot "190-t77-d092-cue-shenqing-hurt-a208"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-093 素材打磨第十三轮自检：2 张新立绘表情（林秀兰 worried / 许野 firm）/ 10 条新表情 cue / 6 条新语音
# 同步：t42 / t43 在 4-04 选项前最后一句现为「你要不要接？」（D-093 改指 linxiulan worried），期望由 linxiulan stern 改为 worried，截图 87 / 89 基线重建
# ===========================================================================
label lw_test_d093_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert renpy.loadable("images/chars/ch_linxiulan_worried.png")
    $ assert renpy.loadable("images/chars/ch_xuye_firm.png")
    $ _n = ("v_lin_a404_close", "v_lin_a404_ask", "v_lin_a404_rain", "v_xu_a402_min", "v_xu_a405_eat", "v_xu_a402_sample")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 10 条新表情 cue（林秀兰 worried 2 / soft 2 / calm 1 / stern 1 / 许野 firm 2 / soft 1 / worried 1）——
    $ _c = LW_VISUAL_TEXT_CUES
    $ assert _c["「你要不要接？」她问。"] == ("show", "linxiulan worried")
    $ assert _c["你站起来说走。林秀兰把你送到门口，说：「路上下雨就躲一躲，别淋着。」"] == ("show", "linxiulan worried")
    $ assert _c["「一周来三天。早上九点到下午四点。按件算，一礼拜三四十块，多劳多得。先干三个月，三个月以后你还想干，咱们再谈。干不下去，也没什么。」"] == ("show", "linxiulan soft")
    $ assert _c["「凉了就再倒。」林秀兰说了一句，低头接着捆她的报纸。"] == ("show", "linxiulan calm")
    $ assert _c["林师傅：「今儿铺子开着。路过就进来坐，不路过也没事。」"] == ("show", "linxiulan soft")
    $ assert _c["「我跟他们讲了，台子先别动。」林秀兰抬起眼皮看着你，「你要是想接，我给你留个头。」"] == ("show", "linxiulan stern")
    $ assert _c["「我不问你在干嘛，也不问你这天过得怎么样。你就发一个字。我回一个字。证明一下今天这人还在，就行。」"] == ("show", "xuye firm")
    $ assert _c["「最低限度的。」他说，「比没有强。」"] == ("show", "xuye firm")
    $ assert _c["许野点点头，没什么意外的样子：「那就记不住。想起来再发。」"] == ("show", "xuye soft")
    $ assert _c["许野等了你几秒，见你不说话，自己先把话岔开了：「行吧。不急着今天说。从明天开始也行。」"] == ("show", "xuye worried")

    # —— 3. 新表情 cue 实际触发（换表情 / 立绘互斥）——
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「你要不要接？」她问。")
    $ assert renpy.showing("linxiulan worried"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「我跟他们讲了，台子先别动。」林秀兰抬起眼皮看着你，「你要是想接，我给你留个头。」")
    $ assert renpy.showing("linxiulan stern")
    $ lw_visual_on_text("「凉了就再倒。」林秀兰说了一句，低头接着捆她的报纸。")
    $ assert renpy.showing("linxiulan calm")
    $ lw_visual_on_text("你站起来说走。林秀兰把你送到门口，说：「路上下雨就躲一躲，别淋着。」")
    $ assert renpy.showing("linxiulan worried")
    $ lw_apply_scene_visual("a3_09")
    $ lw_visual_on_text("林师傅：「今儿铺子开着。路过就进来坐，不路过也没事。」")
    $ assert renpy.showing("linxiulan soft"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「最低限度的。」他说，「比没有强。」")
    $ assert renpy.showing("xuye firm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("许野点点头，没什么意外的样子：「那就记不住。想起来再发。」")
    $ assert renpy.showing("xuye soft")
    $ lw_visual_on_text("许野等了你几秒，见你不说话，自己先把话岔开了：「行吧。不急着今天说。从明天开始也行。」")
    $ assert renpy.showing("xuye worried")
    $ lw_visual_on_text("「我不问你在干嘛，也不问你这天过得怎么样。你就发一个字。我回一个字。证明一下今天这人还在，就行。」")
    $ assert renpy.showing("xuye firm")

    # —— 4. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「铺子我盘给隔壁了，月底交钥匙。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_close.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「你要不要接？」她问。")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_ask.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("你站起来说走。林秀兰把你送到门口，说：「路上下雨就躲一躲，别淋着。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a404_rain.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「最低限度的。」他说，「比没有强。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_min.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「先吃。吃完回去睡一觉。有什么事，明天再说。人吃饱了，事儿就小一点。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a405_eat.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「那今天不算。」他说，「从明天开始。十点前。我给你打个样。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a402_sample.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 5. 截图展示：2 张新表情（由台词 cue 驱动）——
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「你要不要接？」她问。")
    $ assert renpy.showing("linxiulan worried")
    "（D-093 自检 1：裁缝铺工作台 + 林秀兰 worried）"
    $ lw_apply_scene_visual("a3_09")
    $ lw_visual_on_text("林师傅：「今儿铺子开着。路过就进来坐，不路过也没事。」")
    $ assert renpy.showing("linxiulan soft")
    "（D-093 自检 2：八月单间 + 林秀兰 soft）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「最低限度的。」他说，「比没有强。」")
    $ assert renpy.showing("xuye firm")
    "（D-093 自检 3：巷口炒粉摊 + 许野 firm）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("许野点点头，没什么意外的样子：「那就记不住。想起来再发。」")
    $ assert renpy.showing("xuye soft")
    "（D-093 自检 4：巷口炒粉摊 + 许野 soft）"
    $ lw_stop_all_audio()
    return


testcase lw_t78_d093_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d093_start")
    pause 1.0
    $ assert renpy.showing("bg_tailor_workbench") and renpy.showing("linxiulan worried")
    screenshot "191-t78-d093-cue-linxiulan-worried-a404"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_august") and renpy.showing("linxiulan soft")
    screenshot "192-t78-d093-cue-linxiulan-soft-a309"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye firm")
    screenshot "193-t78-d093-cue-xuye-firm-a402"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_night") and renpy.showing("xuye soft")
    screenshot "194-t78-d093-cue-xuye-soft-a402"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-094 素材打磨第十四轮自检：接入补齐（1-07 许野立绘 / 2-03 与 3-06 换景 / 2-04 前段表情）
# + LW_VISUAL_TEXT_CUES 221 → 241（show 235 / hide 2 / bg 4；lw_visual_on_text 新增 bg 动作）
# + 6 条新语音（许野 3 / 沈青 2 / 老吴 1；LW_VOICE_TEXT_CUES 91 → 97；LW_AUDIO_MIX_DB 127 → 133）
# ===========================================================================
label lw_test_d094_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数、动作分布与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ assert LW_VISUAL_BG["a2_03"] == "bg_street_rain" and LW_VISUAL_BG["a3_06"] == "bg_dike_morning_receded"
    $ _n = ("v_xu_a107_view", "v_xu_a107_repair", "v_xu_a204_leave", "v_wu_a203_noon", "v_shen_a203_table", "v_shen_a306_deliver")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n)
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 20 条新 cue 表项 ——
    $ _c = LW_VISUAL_TEXT_CUES
    $ assert _c["「水退了也挺好看的。」许野说。"] == ("show", "xuye soft")
    $ assert _c["他递过来的时候碰到了你的手指，顿了一下：「你手怎么这么凉。」"] == ("show", "xuye worried")
    $ assert _c["「以前在省城修车，」他站起来，把螺壳随手递给你，「哪有工夫看这些。回来这三年，大水没见着几回，滩涂倒是年年看好几遍。」"] == ("show", "xuye soft")
    $ assert _c["他说完，自己先觉得这说法有点好笑，笑了一声，露出虎牙。"] == ("show", "xuye smile")
    $ assert _c["「你问得跟查户口似的。」他笑了一声，也没生气。"] == ("show", "xuye smile")
    $ assert _c["梅雨下了三天。"] == ("bg", "bg_room_overcast")
    $ assert _c["馆里也潮。阅览室靠墙那排书架摸上去发凉，书页软塌塌的，翻的时候没有平时那种脆响。"] == ("bg", "bg_library_reading")
    $ assert _c["「中午趴一会儿。别硬扛。」"] == ("show", "laowu soft")
    $ assert _c["「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」"] == ("show", "laowu calm")
    $ assert _c["雨到晚上还没停。"] == ("hide", "laowu")
    $ assert _c["下班的时候，你专门绕到堤上站了一会儿。河面比星期六高了两格，水位标尺旁边多了一圈湿漉漉的水痕，涨上去，又落回去了一点点。钓鱼的位置空着，只剩一个插在地上的塑料桶。"] == ("bg", "bg_street_rain")
    $ assert _c["回屋，换下潮袜子。屋里东西好像又多了：晾不干的衣服、没来得及倒的垃圾、桌上的旧书。"] == ("bg", "bg_room_night")
    $ assert _c["许野盘腿坐在门槛上，手里拿着把螺丝刀，抬头看见你，露出一颗虎牙。"] == ("show", "xuye smile")
    $ assert _c["「哟，藏经阁肯下来了。」"] == ("show", "xuye smile")
    $ assert _c["「那叫什么？叫沈禾多生分。」他拧了一下螺丝，又拔下来，「你天天在一屋子旧书里待着，不是藏经阁是什么。」"] == ("show", "xuye smile")
    $ assert _c["他抬眼看了看你：「你今天这脸，怎么跟刚从水里捞出来似的。又没睡？」"] == ("show", "xuye worried")
    $ assert _c["「成了。」他直起腰，脸上带点得意，「还有声儿呢。」"] == ("show", "xuye smile")
    $ assert _c["「今年十月，我就走了。」他说，「去云南。那边有个修摩托的改装店，包吃住。」"] == ("show", "xuye calm")
    $ assert _c["「说了三年了。」他自己先笑了，「我知道。去年是去年，前年是前年。」"] == ("show", "xuye smile")
    $ assert _c["回到家，你洗了把脸，躺下了。"] == ("hide", "xuye")

    # —— 3. 1-07 许野立绘 + 表情 cue ——
    $ lw_apply_scene_visual("a1_07")
    $ assert renpy.showing("bg_mudflat_dusk") and not renpy.showing("xuye")
    $ lw_visual_on_label("ink_a1_07_scene_start")
    $ assert renpy.showing("xuye calm"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("「水退了也挺好看的。」许野说。")
    $ assert renpy.showing("xuye soft")
    $ lw_visual_on_text("他递过来的时候碰到了你的手指，顿了一下：「你手怎么这么凉。」")
    $ assert renpy.showing("xuye worried")
    $ lw_visual_on_text("他说完，自己先觉得这说法有点好笑，笑了一声，露出虎牙。")
    $ assert renpy.showing("xuye smile")
    $ lw_visual_on_text("「你问得跟查户口似的。」他笑了一声，也没生气。")
    $ assert renpy.showing("xuye smile")
    $ lw_visual_on_label("ink_a1_07_scene_end")
    $ assert not renpy.showing("xuye")

    # —— 4. 2-03 梅雨：单间阴天 → 图书馆阅览室 → 堤下街梅雨 → 单间夜 + 老吴 hide ——
    $ lw_apply_scene_visual("a2_03")
    $ assert renpy.showing("bg_street_rain")
    $ lw_visual_on_text("梅雨下了三天。")
    $ assert renpy.showing("bg_room_overcast")
    $ lw_visual_on_text("馆里也潮。阅览室靠墙那排书架摸上去发凉，书页软塌塌的，翻的时候没有平时那种脆响。")
    $ assert renpy.showing("bg_library_reading")
    $ lw_visual_on_text("「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」")
    $ assert renpy.showing("laowu worried")
    $ lw_visual_on_text("「中午趴一会儿。别硬扛。」")
    $ assert renpy.showing("laowu soft")
    $ lw_visual_on_text("「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」")
    $ assert renpy.showing("laowu calm")
    $ lw_visual_on_text("雨到晚上还没停。")
    $ assert not renpy.showing("laowu") and renpy.showing("bg_library_reading")
    $ lw_visual_on_text("下班的时候，你专门绕到堤上站了一会儿。河面比星期六高了两格，水位标尺旁边多了一圈湿漉漉的水痕，涨上去，又落回去了一点点。钓鱼的位置空着，只剩一个插在地上的塑料桶。")
    $ assert renpy.showing("bg_street_rain")
    $ lw_visual_on_text("回屋，换下潮袜子。屋里东西好像又多了：晾不干的衣服、没来得及倒的垃圾、桌上的旧书。")
    $ assert renpy.showing("bg_room_night")

    # —— 5. 2-04 外号：许野前段表情 + 结尾 hide ——
    $ lw_apply_scene_visual("a2_04")
    $ assert renpy.showing("bg_room_night") and not renpy.showing("xuye")
    $ lw_visual_on_text("许野盘腿坐在门槛上，手里拿着把螺丝刀，抬头看见你，露出一颗虎牙。")
    $ assert renpy.showing("xuye smile"), [t for t in LW_VISUAL_CHAR_TAGS if renpy.showing(t)]
    $ lw_visual_on_text("他抬眼看了看你：「你今天这脸，怎么跟刚从水里捞出来似的。又没睡？」")
    $ assert renpy.showing("xuye worried")
    $ lw_visual_on_text("「今年十月，我就走了。」他说，「去云南。那边有个修摩托的改装店，包吃住。」")
    $ assert renpy.showing("xuye calm")
    $ lw_visual_on_text("「说了三年了。」他自己先笑了，「我知道。去年是去年，前年是前年。」")
    $ assert renpy.showing("xuye smile")
    $ lw_visual_on_text("回到家，你洗了把脸，躺下了。")
    $ assert not renpy.showing("xuye") and renpy.showing("bg_room_night")
    $ lw_visual_on_label("ink_a2_04_b_out")
    $ assert renpy.showing("bg_mudflat_night") and renpy.showing("xuye calm")
    $ lw_visual_on_label("ink_a2_04_scene_end")
    $ assert not renpy.showing("xuye")

    # —— 6. 3-06 水退了：单间八月 → 早市 → 堤上晨景 → 白滩涂 → 回早市 ——
    $ lw_apply_scene_visual("a3_06")
    $ assert renpy.showing("bg_dike_morning_receded")
    $ lw_visual_on_label("ink_a3_06_scene_start")
    $ assert renpy.showing("bg_room_august")
    $ lw_visual_on_label("ink_a3_06_street")
    $ assert renpy.showing("bg_lane_market")
    $ lw_visual_on_label("ink_a3_06_dike")
    $ assert renpy.showing("bg_dike_morning_receded")
    $ lw_visual_on_label("ink_a3_06_mudline")
    $ assert renpy.showing("bg_dike_morning_receded")
    $ lw_visual_on_label("ink_a3_06_flat")
    $ assert renpy.showing("bg_mudflat_day")
    $ lw_visual_on_label("ink_a3_06_call")
    $ assert renpy.showing("bg_mudflat_day")
    $ lw_visual_on_label("ink_a3_06_tail")
    $ assert renpy.showing("bg_lane_market")
    $ lw_visual_on_label("ink_a3_06_scene_end")
    $ assert renpy.showing("bg_lane_market")

    # —— 7. 6 条新语音按台词原文触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「水退了也挺好看的。」许野说。")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a107_view.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「以前在省城修车，」他站起来，把螺壳随手递给你，「哪有工夫看这些。回来这三年，大水没见着几回，滩涂倒是年年看好几遍。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a107_repair.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「今年十月，我就走了。」他说，「去云南。那边有个修摩托的改装店，包吃住。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a204_leave.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「中午趴一会儿。别硬扛。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a203_noon.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「哟，」姐姐的声音亮了起来，「我就说嘛。你按表来，准没错。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a203_table.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「你要是懒得出门，姐给你送过去也行。」她说得很快，像怕你拒绝，又像在给你留一条后路，「不过你要是愿意来——」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a306_deliver.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 8. 截图：6 张（1-07 立绘 / 2-03 换景 / 2-04 前段 / 3-06 换景）——
    $ lw_apply_scene_visual("a1_07")
    $ lw_visual_on_label("ink_a1_07_scene_start")
    $ lw_visual_on_text("他递过来的时候碰到了你的手指，顿了一下：「你手怎么这么凉。」")
    "（D-094 自检 1：1-07 退水滩涂 + 许野 worried）"
    $ lw_apply_scene_visual("a2_03")
    $ lw_visual_on_text("梅雨下了三天。")
    "（D-094 自检 2：2-03 梅雨·单间阴天）"
    $ lw_visual_on_text("馆里也潮。阅览室靠墙那排书架摸上去发凉，书页软塌塌的，翻的时候没有平时那种脆响。")
    $ lw_visual_on_text("「中午趴一会儿。别硬扛。」")
    "（D-094 自检 3：2-03 图书馆阅览室 + 老吴 soft）"
    $ lw_apply_scene_visual("a2_04")
    $ lw_visual_on_text("许野盘腿坐在门槛上，手里拿着把螺丝刀，抬头看见你，露出一颗虎牙。")
    "（D-094 自检 4：2-04 7 号楼门口 + 许野 smile）"
    $ lw_apply_scene_visual("a3_06")
    $ lw_visual_on_label("ink_a3_06_dike")
    "（D-094 自检 5：3-06 堤上晨景）"
    $ lw_visual_on_label("ink_a3_06_flat")
    "（D-094 自检 6：3-06 白滩涂）"
    $ lw_stop_all_audio()
    return


testcase lw_t79_d094_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d094_start")
    pause 1.0
    $ assert renpy.showing("bg_mudflat_dusk") and renpy.showing("xuye worried")
    screenshot "195-t79-d094-a107-xuye-worried"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_overcast") and not renpy.showing("xuye") and not renpy.showing("laowu")
    screenshot "196-t79-d094-a203-room-overcast"
    advance
    pause 0.3
    $ assert renpy.showing("bg_library_reading") and renpy.showing("laowu soft")
    screenshot "197-t79-d094-a203-library-laowu-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_night") and renpy.showing("xuye smile")
    screenshot "198-t79-d094-a204-xuye-smile"
    advance
    pause 0.3
    $ assert renpy.showing("bg_dike_morning_receded")
    screenshot "199-t79-d094-a306-dike-morning"
    advance
    pause 0.3
    $ assert renpy.showing("bg_mudflat_day")
    screenshot "200-t79-d094-a306-mudflat-day"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-095 素材打磨第十五轮自检：遗留背景清理（3 个未引用 image 定义移除、文件外置归档）
# + 重点台词 / 换景 cue +6（LW_VISUAL_TEXT_CUES 241 → 247：show 236 / hide 2 / bg 9）
# + 6 条新语音（沈青 4 / 老吴 1 / 林秀兰 1；LW_VOICE_TEXT_CUES 97 → 103；LW_AUDIO_MIX_DB 133 → 139）
# + 2 条既有语音混音增益修正（a4_03 nosheet −2.2 → −1.0 / waitmsg −2.4 → −0.7）
# ===========================================================================
label lw_test_d095_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数、动作分布与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ _n95 = ("v_wu_a101_arrive", "v_shen_a108_sticker", "v_shen_a201_tick", "v_shen_a309_food", "v_shen_a406_wind", "v_lin_a408_buttons")
    $ assert all(renpy.loadable("audio/voice/" + n + ".mp3") for n in _n95)
    $ assert all(("audio/voice/" + n + ".mp3") in LW_AUDIO_MIX_DB for n in _n95)
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 6 条新视觉 cue 表项 ——
    $ _c95 = LW_VISUAL_TEXT_CUES
    $ assert _c95["「来了。」他说。"] == ("show", "laowu soft")
    $ assert _c95["然后你站起来，把纸照原样折好，塞回去，把手机揣回兜里，往洪闸巷走。"] == ("bg", "bg_alley_night")
    $ assert _c95["上到三楼，你掏钥匙开门。屋里和你早上走的时候一样，水池里的碗还泡着。"] == ("bg", "bg_room_night")
    $ assert _c95["经过巷口，卖炒粉的摊子已经支起来了。油烟混着桂花的味道，有点怪，又有点让人踏实。"] == ("bg", "bg_alley_stall_night")
    $ assert _c95["进了门，你把钥匙放在鞋柜上，站了一会儿，才想起来开灯。"] == ("bg", "bg_room_night")
    $ assert _c95["你从堤上走下去，走进那条亮着灯的街。"] == ("bg", "bg_alley_night")
    $ _legacy95 = ("images/bg/bg_09_sister_home.png", "images/bg/bg_08_tailor_open.png", "images/bg/bg_03_library_sorting.png", "video/bg09_sister_home_loop.webm", "video/bg08_tailor_open_loop.webm", "video/bg03_library_sorting_loop.webm")
    $ assert all(not renpy.loadable(n) for n in _legacy95)

    # —— 3. 6 条新语音（原文键 + 混音数值）与 2 条修正 ——
    $ _v95 = LW_VOICE_TEXT_CUES
    $ assert _v95["「来了。」他说。"] == "audio/voice/v_wu_a101_arrive.mp3"
    $ assert _v95["「贴好了。第一天，从今晚开始。十一点前睡哦。」"] == "audio/voice/v_shen_a108_sticker.mp3"
    $ assert _v95["「今天打勾了吗？」"] == "audio/voice/v_shen_a201_tick.mp3"
    $ assert _v95["姐姐：「今天不问你。记得吃口饭。」"] == "audio/voice/v_shen_a309_food.mp3"
    $ assert _v95["过了一会儿，姐姐回：「好。风大，外套穿好。」没有问走了多久，没有问和谁，也没有问表。"] == "audio/voice/v_shen_a406_wind.mp3"
    $ assert _v95["林秀兰回得很短：“知道了。扣子放筐里。”"] == "audio/voice/v_lin_a408_buttons.mp3"
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a403_nosheet.mp3"] == -1.1
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a403_waitmsg.mp3"] == -1.6
    $ lw_stop_voice()
    $ lw_voice_on_text("「来了。」他说。")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a101_arrive.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「贴好了。第一天，从今晚开始。十一点前睡哦。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a108_sticker.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「今天打勾了吗？」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a201_tick.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("姐姐：「今天不问你。记得吃口饭。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a309_food.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("过了一会儿，姐姐回：「好。风大，外套穿好。」没有问走了多久，没有问和谁，也没有问表。")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a406_wind.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("林秀兰回得很短：“知道了。扣子放筐里。”")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a408_buttons.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 视觉 cue 行为（1-01 老吴 soft / 1-08 换景 2 / 4-06 换景 2 / 4-08 换景 1）——
    $ lw_apply_scene_visual("a1_01")
    $ assert renpy.showing("bg_dike_morning")
    $ lw_visual_on_text("「来了。」他说。")
    $ assert renpy.showing("laowu soft")
    $ lw_apply_scene_visual("a1_08")
    $ assert renpy.showing("bg_dike_dusk")
    $ lw_visual_on_text("然后你站起来，把纸照原样折好，塞回去，把手机揣回兜里，往洪闸巷走。")
    $ assert renpy.showing("bg_alley_night")
    $ lw_visual_on_text("上到三楼，你掏钥匙开门。屋里和你早上走的时候一样，水池里的碗还泡着。")
    $ assert renpy.showing("bg_room_night")
    $ lw_apply_scene_visual("a4_06")
    $ assert renpy.showing("bg_dike_october")
    $ lw_visual_on_text("经过巷口，卖炒粉的摊子已经支起来了。油烟混着桂花的味道，有点怪，又有点让人踏实。")
    $ assert renpy.showing("bg_alley_stall_night")
    $ lw_visual_on_text("进了门，你把钥匙放在鞋柜上，站了一会儿，才想起来开灯。")
    $ assert renpy.showing("bg_room_night")
    $ lw_apply_scene_visual("a4_08")
    $ assert renpy.showing("bg_dike_evening")
    $ lw_visual_on_text("你从堤上走下去，走进那条亮着灯的街。")
    $ assert renpy.showing("bg_alley_night")

    # —— 5. 截图：6 张（201～206）——
    $ lw_apply_scene_visual("a1_01")
    $ lw_visual_on_text("「来了。」他说。")
    "（D-095 自检 1：1-01 图书馆老馆门口 + 老吴 soft）"
    $ lw_apply_scene_visual("a1_08")
    $ lw_visual_on_text("然后你站起来，把纸照原样折好，塞回去，把手机揣回兜里，往洪闸巷走。")
    "（D-095 自检 2：1-08 回巷 · 洪闸巷夜）"
    $ lw_visual_on_text("上到三楼，你掏钥匙开门。屋里和你早上走的时候一样，水池里的碗还泡着。")
    "（D-095 自检 3：1-08 回屋 · 单间夜）"
    $ lw_apply_scene_visual("a4_06")
    $ lw_visual_on_text("经过巷口，卖炒粉的摊子已经支起来了。油烟混着桂花的味道，有点怪，又有点让人踏实。")
    "（D-095 自检 4：4-06 巷口炒粉摊 · 秋夜）"
    $ lw_visual_on_text("进了门，你把钥匙放在鞋柜上，站了一会儿，才想起来开灯。")
    "（D-095 自检 5：4-06 回屋 · 单间夜）"
    $ lw_apply_scene_visual("a4_08")
    $ lw_visual_on_text("你从堤上走下去，走进那条亮着灯的街。")
    "（D-095 自检 6：4-08 走进亮灯的街 · 洪闸巷夜）"
    $ lw_stop_all_audio()
    return


testcase lw_t80_d095_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d095_start")
    pause 1.0
    $ assert renpy.showing("bg_dike_morning") and renpy.showing("laowu soft")
    screenshot "201-t80-d095-a101-laowu-soft"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_night") and not renpy.showing("laowu")
    screenshot "202-t80-d095-a108-alley-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_night")
    screenshot "203-t80-d095-a108-room-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_stall_night")
    screenshot "204-t80-d095-a406-stall-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_room_night")
    screenshot "205-t80-d095-a406-room-night"
    advance
    pause 0.3
    $ assert renpy.showing("bg_alley_night")
    screenshot "206-t80-d095-a408-alley-night"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
# ===========================================================================
# D-096 素材打磨第十六轮自检：重点台词表情 cue +17（LW_VISUAL_TEXT_CUES 247 → 264：show 253 / hide 2 / bg 9）
# + 语音收尾 QA（6 条去冗余停顿重编；49 条混音增益按“有效峰值 ≤ −0.5 dBFS”重算，语音条目仍 108）
# ===========================================================================
label lw_test_d096_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数、动作分布与混音/语音条目 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert sum(1 for k in LW_AUDIO_MIX_DB if k.startswith("audio/voice/")) == 130
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. D-096 语音收尾 QA 代表值（全量 108 条见 audio-qa-d096.md）——
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a302_slow.mp3"] == -1.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_xu_a402_rule.mp3"] == -0.9
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a407_door.mp3"] == -1.5
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_xu_a305_lamp.mp3"] == -1.9
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a201_tick.mp3"] == -0.3
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a405_light.mp3"] == -2.8
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a108_sticker.mp3"] == -1.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a309_food.mp3"] == -3.2
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a406_wind.mp3"] == -0.2
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_lin_a408_buttons.mp3"] == -0.3

    # —— 3. 17 条新表情 cue 表项 ——
    $ assert LW_VISUAL_TEXT_CUES["「先做一个月。」她顿了顿，又补了一句，「你只要做到这些，肯定就缓过来了。」"] == ("show", "shenqing firm")
    $ assert LW_VISUAL_TEXT_CUES["「嗯！」姐姐应得很快，像怕你反悔，「姐信你。」"] == ("show", "shenqing smile")
    $ assert LW_VISUAL_TEXT_CUES["「中午吃了没？」她问，头也没抬。"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」"] == ("show", "shenqing hurt")
    $ assert LW_VISUAL_TEXT_CUES["「你怕姐失望，怕到连一句『没做到』都不敢说。」她低头看着那张表，声音慢下来，「表画得越细，你越不敢说。姐还当你是在配合。」"] == ("show", "shenqing tired")
    $ assert LW_VISUAL_TEXT_CUES["「你发‘在’，我回‘嗯’。哪天你发不了，就发‘今天不行’。我也回你一个‘嗯’。别的都不问。」"] == ("show", "xuye firm")
    $ assert LW_VISUAL_TEXT_CUES["「那今天不算。」他说，「从明天开始。十点前。我给你打个样。」"] == ("show", "xuye smile")
    $ assert LW_VISUAL_TEXT_CUES["「不贴了？」她问。"] == ("show", "shenqing worried")
    $ assert LW_VISUAL_TEXT_CUES["「……成。」她点头，点得很慢，「姐等你消息。你不发，姐就不来。」"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["「铺子我盘给隔壁了，月底交钥匙。」"] == ("show", "linxiulan calm")
    $ assert LW_VISUAL_TEXT_CUES["「卷尺、划粉、扣子盒，都搁在台子左边第二个抽屉。缝纫机我要搬走，那是我自己的。台子、抽屉，还有柜台上接的零活，给你留三个月。」"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["「站一会儿。」她看着前面，「你放心，不上楼。」"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["许野看见了，说：「我重新给你拿一双。」你说不用，他已经抽了一双新的过来，放在你手边，把那副掰坏的收走了。"] == ("show", "xuye soft")
    $ assert LW_VISUAL_TEXT_CUES["姐回头看你，压低声音，眼睛里亮亮的：“我就说吧，按表来总是有用的。”"] == ("show", "shenqing smile")
    $ assert LW_VISUAL_TEXT_CUES["“你也别多想。我又不是什么重要的人。”他说完自己笑了一下，觉得这话有点酸，补了一句，“我的意思是，你发你的，我回我的。不耽误。”"] == ("show", "xuye tired")
    $ assert LW_VISUAL_TEXT_CUES["你把后门钥匙从钥匙串上取下来，递到她手里。她接过去，在掌心里掂了一下，说：“这把锁起雾天爱卡，要往左多带半圈。”"] == ("show", "linxiulan calm")
    $ assert LW_VISUAL_TEXT_CUES["「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」"] == ("show", "shenqing worried")

    # —— 4. 17 条新 cue 行为（逐场景 apply 后触发）——
    $ lw_apply_scene_visual("a1_06")
    $ lw_visual_on_text("「先做一个月。」她顿了顿，又补了一句，「你只要做到这些，肯定就缓过来了。」")
    $ assert renpy.showing("shenqing firm"), "shenqing firm"
    $ lw_visual_on_text("「嗯！」姐姐应得很快，像怕你反悔，「姐信你。」")
    $ assert renpy.showing("shenqing smile"), "shenqing smile"
    $ lw_apply_scene_visual("a2_02")
    $ lw_visual_on_text("「中午吃了没？」她问，头也没抬。")
    $ assert renpy.showing("linxiulan soft"), "linxiulan soft"
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」")
    $ assert renpy.showing("shenqing hurt"), "shenqing hurt"
    $ lw_visual_on_text("「你怕姐失望，怕到连一句『没做到』都不敢说。」她低头看着那张表，声音慢下来，「表画得越细，你越不敢说。姐还当你是在配合。」")
    $ assert renpy.showing("shenqing tired"), "shenqing tired"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「你发‘在’，我回‘嗯’。哪天你发不了，就发‘今天不行’。我也回你一个‘嗯’。别的都不问。」")
    $ assert renpy.showing("xuye firm"), "xuye firm"
    $ lw_visual_on_text("「那今天不算。」他说，「从明天开始。十点前。我给你打个样。」")
    $ assert renpy.showing("xuye smile"), "xuye smile"
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「不贴了？」她问。")
    $ assert renpy.showing("shenqing worried"), "shenqing worried"
    $ lw_visual_on_text("「……成。」她点头，点得很慢，「姐等你消息。你不发，姐就不来。」")
    $ assert renpy.showing("shenqing warm"), "shenqing warm"
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「铺子我盘给隔壁了，月底交钥匙。」")
    $ assert renpy.showing("linxiulan calm"), "linxiulan calm"
    $ lw_visual_on_text("「卷尺、划粉、扣子盒，都搁在台子左边第二个抽屉。缝纫机我要搬走，那是我自己的。台子、抽屉，还有柜台上接的零活，给你留三个月。」")
    $ assert renpy.showing("linxiulan soft"), "linxiulan soft"
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("「站一会儿。」她看着前面，「你放心，不上楼。」")
    $ assert renpy.showing("shenqing warm"), "shenqing warm"
    $ lw_visual_on_text("许野看见了，说：「我重新给你拿一双。」你说不用，他已经抽了一双新的过来，放在你手边，把那副掰坏的收走了。")
    $ assert renpy.showing("xuye soft"), "xuye soft"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_text("姐回头看你，压低声音，眼睛里亮亮的：“我就说吧，按表来总是有用的。”")
    $ assert renpy.showing("shenqing smile"), "shenqing smile"
    $ lw_visual_on_text("“你也别多想。我又不是什么重要的人。”他说完自己笑了一下，觉得这话有点酸，补了一句，“我的意思是，你发你的，我回我的。不耽误。”")
    $ assert renpy.showing("xuye tired"), "xuye tired"
    $ lw_visual_on_text("你把后门钥匙从钥匙串上取下来，递到她手里。她接过去，在掌心里掂了一下，说：“这把锁起雾天爱卡，要往左多带半圈。”")
    $ assert renpy.showing("linxiulan calm"), "linxiulan calm"
    $ lw_visual_on_text("「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」")
    $ assert renpy.showing("shenqing worried"), "shenqing worried"

    # —— 5. 截图：6 张（207～212）——
    $ lw_apply_scene_visual("a1_06")
    $ lw_visual_on_text("「先做一个月。」她顿了顿，又补了一句，「你只要做到这些，肯定就缓过来了。」")
    "（D-096 自检 1：1-06 姐姐递表 + 沈青 firm）"
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」")
    "（D-096 自检 2：3-07 被问打勾 + 沈青 hurt）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_label("ink_a4_02_b_stall")
    $ lw_visual_on_text("「你发‘在’，我回‘嗯’。哪天你发不了，就发‘今天不行’。我也回你一个‘嗯’。别的都不问。」")
    "（D-096 自检 3：4-02 炒粉摊约定 + 许野 firm）"
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「卷尺、划粉、扣子盒，都搁在台子左边第二个抽屉。缝纫机我要搬走，那是我自己的。台子、抽屉，还有柜台上接的零活，给你留三个月。」")
    "（D-096 自检 4：4-04 工作台 + 林秀兰 soft）"
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_label("ink_a4_05_a_start")
    $ lw_visual_on_text("「站一会儿。」她看着前面，「你放心，不上楼。」")
    "（D-096 自检 5：4-05 蓝伞下 + 沈青 warm）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_a2")
    $ lw_visual_on_text("姐回头看你，压低声音，眼睛里亮亮的：“我就说吧，按表来总是有用的。”")
    "（D-096 自检 6：4-07 E-A2 + 沈青 smile）"
    $ lw_stop_all_audio()
    return


testcase lw_t81_d096_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d096_start")
    pause 1.0
    $ assert renpy.showing("shenqing firm")
    screenshot "207-t81-d096-a106-shenqing-firm"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing hurt")
    screenshot "208-t81-d096-a307-shenqing-hurt"
    advance
    pause 0.3
    $ assert renpy.showing("xuye firm")
    screenshot "209-t81-d096-a402-xuye-firm"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan soft")
    screenshot "210-t81-d096-a404-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing warm")
    screenshot "211-t81-d096-a405-shenqing-warm"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing smile")
    screenshot "212-t81-d096-a407-shenqing-smile"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-097 素材打磨第十七轮自检：3 张新立绘表情（沈青 stern / 许野 hurt / 林秀兰 firm）
# + 6 条新语音 + 12 条新表情 cue（LW_VISUAL_TEXT_CUES 264 → 276：show 265 / hide 2 / bg 9）
# + 复用与缺口审计 / 108 条语音听审清单
# ===========================================================================
label lw_test_d097_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数、动作分布与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert sum(1 for k in LW_AUDIO_MIX_DB if k.startswith("audio/voice/")) == 130
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ assert all(v[0] in ("show", "hide", "bg") for v in LW_VISUAL_TEXT_CUES.values())
    $ assert all(renpy.loadable("images/chars/" + n + ".png") for n in ("ch_shenqing_stern", "ch_xuye_hurt", "ch_linxiulan_firm"))
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 6 条新语音（原文键 + 文件 + 混音数值）——
    $ assert LW_VOICE_TEXT_CUES["「那就慢慢过。」"] == "audio/voice/v_wu_a102_slow.mp3"
    $ assert LW_VOICE_TEXT_CUES["「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」"] == "audio/voice/v_wu_a203_rain.mp3"
    $ assert LW_VOICE_TEXT_CUES["「姐今天不让你补。」她说，「也不问你哪几格是真的。你不想说，就先不说。」"] == "audio/voice/v_shen_a307_nopatch.mp3"
    $ assert LW_VOICE_TEXT_CUES["「姐把那张表收起来了。」她说，「没往你门上贴。你要是……你要是哪天觉得能行，跟姐说一声。不行就算了。」"] == "audio/voice/v_shen_a403_table.mp3"
    $ assert LW_VOICE_TEXT_CUES["「睡一觉，明天就缓过来了。你就是累的。」"] == "audio/voice/v_xu_a303_rest.mp3"
    $ assert LW_VOICE_TEXT_CUES["有回你分完最后一格，她把老花镜摘下来，说：“明天那筐大的，你早点来。”"] == "audio/voice/v_lin_a408_early.mp3"
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a102_slow.mp3"] == -1.5
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a203_rain.mp3"] == -1.7
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a307_nopatch.mp3"] == -0.8
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a403_table.mp3"] == -1.2
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_xu_a303_rest.mp3"] == -3.1
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_lin_a408_early.mp3"] == -0.6

    # —— 3. 6 条新语音触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「那就慢慢过。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a102_slow.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a203_rain.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐今天不让你补。」她说，「也不问你哪几格是真的。你不想说，就先不说。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_nopatch.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「姐把那张表收起来了。」她说，「没往你门上贴。你要是……你要是哪天觉得能行，跟姐说一声。不行就算了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a403_table.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「睡一觉，明天就缓过来了。你就是累的。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a303_rest.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("有回你分完最后一格，她把老花镜摘下来，说：“明天那筐大的，你早点来。”")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a408_early.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 12 条新表情 cue 表项 ——
    $ assert LW_VISUAL_TEXT_CUES["「你糊弄姐？」声音一下子高了上去。她自己也被吓了一跳，压低了些：「姐天天惦记你这张表，一格一格地问，你就这么糊弄姐？」"] == ("show", "shenqing stern")
    $ assert LW_VISUAL_TEXT_CUES["他把身子转回去，眼睛又落到屏幕上：「我也歇两天。咱俩都歇歇。」"] == ("show", "xuye hurt")
    $ assert LW_VISUAL_TEXT_CUES["「行。你回去想。月底前给我个话。」"] == ("show", "linxiulan firm")
    $ assert LW_VISUAL_TEXT_CUES["他抬头看了你一眼：「你脸怎么这么白？没吃早饭啊？」"] == ("show", "xuye worried")
    $ assert LW_VISUAL_TEXT_CUES["针停了。林秀兰头也没回：「昨晚没睡？」"] == ("show", "linxiulan worried")
    $ assert LW_VISUAL_TEXT_CUES["她说着，声音低下去，瞟了一眼妈和二姨，把后半句咽了回去。再开口时，带着一点小心：「是不是这几天太热了，没睡好？药按时吃了没有？」"] == ("show", "shenqing worried")
    $ assert LW_VISUAL_TEXT_CUES["「不是头一回了，也不是最后一回。」"] == ("show", "linxiulan tired")
    $ assert LW_VISUAL_TEXT_CUES["「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」"] == ("show", "shenqing firm")
    $ assert LW_VISUAL_TEXT_CUES["过了一会儿，他说：「堤上夜里风硬。坐久了，肩膀要受凉。」"] == ("show", "xuye soft")
    $ assert LW_VISUAL_TEXT_CUES["许野夹了一筷子粉，吹了吹：“还没定。走之前跟你说。”"] == ("show", "xuye tired")
    $ assert LW_VISUAL_TEXT_CUES["「可姐这张嘴，还是没忍住。」她指了指自己的嘴，轻轻拍了一下，「你继续说。姐听着。」"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["「我也不是非留给谁。没人接，就让他们搬走，省得占地方。」"] == ("show", "linxiulan calm")

    # —— 5. 12 条新 cue 行为（逐场景 apply 后触发）——
    $ lw_apply_scene_visual("a2_08")
    $ lw_visual_on_text("「你糊弄姐？」声音一下子高了上去。她自己也被吓了一跳，压低了些：「姐天天惦记你这张表，一格一格地问，你就这么糊弄姐？」")
    $ assert renpy.showing("shenqing stern"), "shenqing stern"
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_text("他把身子转回去，眼睛又落到屏幕上：「我也歇两天。咱俩都歇歇。」")
    $ assert renpy.showing("xuye hurt"), "xuye hurt"
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「行。你回去想。月底前给我个话。」")
    $ assert renpy.showing("linxiulan firm"), "linxiulan firm"
    $ lw_apply_scene_visual("a1_04")
    $ lw_visual_on_text("他抬头看了你一眼：「你脸怎么这么白？没吃早饭啊？」")
    $ assert renpy.showing("xuye worried"), "xuye worried"
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_text("针停了。林秀兰头也没回：「昨晚没睡？」")
    $ assert renpy.showing("linxiulan worried"), "linxiulan worried"
    $ lw_apply_scene_visual("a2_05")
    $ lw_visual_on_text("她说着，声音低下去，瞟了一眼妈和二姨，把后半句咽了回去。再开口时，带着一点小心：「是不是这几天太热了，没睡好？药按时吃了没有？」")
    $ assert renpy.showing("shenqing worried"), "shenqing worried"
    $ lw_apply_scene_visual("a3_04")
    $ lw_visual_on_text("「不是头一回了，也不是最后一回。」")
    $ assert renpy.showing("linxiulan tired"), "linxiulan tired"
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」")
    $ assert renpy.showing("shenqing firm"), "shenqing firm"
    $ lw_apply_scene_visual("a3_08")
    $ lw_visual_on_text("过了一会儿，他说：「堤上夜里风硬。坐久了，肩膀要受凉。」")
    $ assert renpy.showing("xuye soft"), "xuye soft"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_text("许野夹了一筷子粉，吹了吹：“还没定。走之前跟你说。”")
    $ assert renpy.showing("xuye tired"), "xuye tired"
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「可姐这张嘴，还是没忍住。」她指了指自己的嘴，轻轻拍了一下，「你继续说。姐听着。」")
    $ assert renpy.showing("shenqing warm"), "shenqing warm"
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「我也不是非留给谁。没人接，就让他们搬走，省得占地方。」")
    $ assert renpy.showing("linxiulan calm"), "linxiulan calm"

    # —— 6. 截图：6 张（213～218）——
    $ lw_apply_scene_visual("a2_08")
    $ lw_visual_on_text("「你糊弄姐？」声音一下子高了上去。她自己也被吓了一跳，压低了些：「姐天天惦记你这张表，一格一格地问，你就这么糊弄姐？」")
    "（D-097 自检 1：2-08 姐姐质问 + 沈青 stern 新表情）"
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_text("他把身子转回去，眼睛又落到屏幕上：「我也歇两天。咱俩都歇歇。」")
    "（D-097 自检 2：3-03 许野说都歇歇 + 许野 hurt 新表情）"
    $ lw_apply_scene_visual("a4_04")
    $ lw_visual_on_text("「行。你回去想。月底前给我个话。」")
    "（D-097 自检 3：4-04 林秀兰把话说定 + 林秀兰 firm 新表情）"
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_text("针停了。林秀兰头也没回：「昨晚没睡？」")
    "（D-097 自检 4：1-05 裁缝铺 + 林秀兰 worried 新 cue）"
    $ lw_apply_scene_visual("a3_07")
    $ lw_visual_on_text("「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」")
    "（D-097 自检 5：3-07 姐姐把话说透 + 沈青 firm 新 cue）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_label("ink_a4_07_e_b1")
    $ lw_visual_on_text("许野夹了一筷子粉，吹了吹：“还没定。走之前跟你说。”")
    "（D-097 自检 6：4-07 E-B1 + 许野 tired 新 cue）"
    $ lw_stop_all_audio()
    return


testcase lw_t82_d097_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d097_start")
    pause 1.0
    $ assert renpy.showing("shenqing stern")
    screenshot "213-t82-d097-a208-shenqing-stern"
    advance
    pause 0.3
    $ assert renpy.showing("xuye hurt")
    screenshot "214-t82-d097-a303-xuye-hurt"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan firm")
    screenshot "215-t82-d097-a404-linxiulan-firm"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan worried")
    screenshot "216-t82-d097-a105-linxiulan-worried"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing firm")
    screenshot "217-t82-d097-a307-shenqing-firm"
    advance
    pause 0.3
    $ assert renpy.showing("xuye tired")
    screenshot "218-t82-d097-a407-xuye-tired"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-098 素材打磨第十八轮自检：老吴第 7 张表情（laowu firm）
# + 6 条老吴高光语音 + 12 条新表情 cue（LW_VISUAL_TEXT_CUES 276 → 288：show 277 / hide 2 / bg 9）
# + 1 条既有 cue 重挂（3-01 [23] laowu soft → firm）
# ===========================================================================
label lw_test_d098_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert sum(1 for k in LW_AUDIO_MIX_DB if k.startswith("audio/voice/")) == 130
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ assert renpy.loadable("images/chars/ch_laowu_firm.png")
    $ assert all(renpy.loadable(n) for n in LW_VOICE_TEXT_CUES.values())

    # —— 2. 6 条老吴新语音（原文键 + 文件 + 混音数值）——
    $ assert LW_VOICE_TEXT_CUES["「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」"] == "audio/voice/v_wu_a102_inventory.mp3"
    $ assert LW_VOICE_TEXT_CUES["吃完，老吴说：「下午有个小孩老来问那套《十万个为什么》，你帮着看看。」"] == "audio/voice/v_wu_a102_kid.mp3"
    $ assert LW_VOICE_TEXT_CUES["「嗯。」他把搪瓷杯里最后一口水喝完，「明天那批旧书还过不完？」"] == "audio/voice/v_wu_a102_unfinished.mp3"
    $ assert LW_VOICE_TEXT_CUES["「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」"] == "audio/voice/v_wu_a301_coming.mp3"
    $ assert LW_VOICE_TEXT_CUES["十点多，二楼的旧书整理室已经码起了一排小山。合订本按年份，报纸按月份，斜着靠稳，压上镇纸。老吴上来瞧了一眼，数了数，说：「行。比我自己摆得齐。」"] == "audio/voice/v_wu_a301_tidy.mp3"
    $ assert LW_VOICE_TEXT_CUES["「早上出门天好。忘了。」"] == "audio/voice/v_wu_a301_forgot.mp3"
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a102_inventory.mp3"] == -1.1
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a102_kid.mp3"] == -0.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a102_unfinished.mp3"] == -0.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a301_coming.mp3"] == -0.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a301_tidy.mp3"] == -0.6
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a301_forgot.mp3"] == -0.6

    # —— 3. 6 条新语音触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a102_inventory.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("吃完，老吴说：「下午有个小孩老来问那套《十万个为什么》，你帮着看看。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a102_kid.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「嗯。」他把搪瓷杯里最后一口水喝完，「明天那批旧书还过不完？」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a102_unfinished.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_coming.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("十点多，二楼的旧书整理室已经码起了一排小山。合订本按年份，报纸按月份，斜着靠稳，压上镇纸。老吴上来瞧了一眼，数了数，说：「行。比我自己摆得齐。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_tidy.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「早上出门天好。忘了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a301_forgot.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 12 条新表情 cue + 1 条重挂 ——
    $ assert LW_VISUAL_TEXT_CUES["「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」"] == ("show", "laowu firm")
    $ assert LW_VISUAL_TEXT_CUES["「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」"] == ("show", "laowu calm")
    $ assert LW_VISUAL_TEXT_CUES["老吴把二楼那台旧除湿机搬了下来，插上电，机器嗡地一声响起来，像个老头清了清嗓子。"] == ("show", "laowu calm")
    $ assert LW_VISUAL_TEXT_CUES["老吴正弯着腰，拖一只湿了半边的蛇皮袋。裤脚卷到膝盖上头，一只脚踩在台阶下的水里，那只搪瓷杯搁在台阶最高一级，还在冒热气。"] == ("show", "laowu tired")
    $ assert LW_VISUAL_TEXT_CUES["「早上出门天好。忘了。」"] == ("show", "laowu soft")
    $ assert LW_VISUAL_TEXT_CUES["她提着一袋苹果，站在门口，没进来。说了一会儿话：早点睡，别总关在屋里，白天出去走走，晒晒太阳；又说她托人问了社区那边有没有什么活动。临走的时候，她把苹果放在鞋柜上，往里看了一眼，说：「你最近是不是又没好好吃饭。」"] == ("show", "shenqing worried")
    $ assert LW_VISUAL_TEXT_CUES["「扣子按颜色分。深色的放左边这格，浅色的放右边。别串色。分完再叫我。」"] == ("show", "linxiulan calm")
    $ assert LW_VISUAL_TEXT_CUES["你“嗯”了一声，把红扣子放进左边的格子。林秀兰说：「那就好。手上有事做，人就不容易胡思乱想。」她说完，低头换了线。"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["你“嗯”了一声，说再想想。她点头：「行。想不明白就别硬想。也不是什么非做不可的事。」"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["“那就好。”姐在那头长长出了一口气，“那姐就放心了。下周姐给你带新被单，啊。”"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["你问他。话一出口，你自己先愣了。许野也愣了一下，然后低头笑了笑：“发给我就行。人在不在，手机总是在的。”"] == ("show", "xuye soft")
    $ assert LW_VISUAL_TEXT_CUES["“吃吧。吃完把门带上。”"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["“走吧。车不等人。”"] == ("show", "linxiulan calm")

    # —— 5. 行为：逐场景 apply 后触发 ——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("老吴正弯着腰，拖一只湿了半边的蛇皮袋。裤脚卷到膝盖上头，一只脚踩在台阶下的水里，那只搪瓷杯搁在台阶最高一级，还在冒热气。")
    $ assert renpy.showing("laowu tired"), "laowu tired"
    $ lw_visual_on_text("「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」")
    $ assert renpy.showing("laowu firm"), "laowu firm"
    $ lw_visual_on_text("「早上出门天好。忘了。」")
    $ assert renpy.showing("laowu soft"), "laowu soft"
    $ lw_apply_scene_visual("a1_02")
    $ lw_visual_on_text("「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」")
    $ assert renpy.showing("laowu calm"), "laowu calm"
    $ lw_apply_scene_visual("a2_03")
    $ lw_visual_on_text("老吴把二楼那台旧除湿机搬了下来，插上电，机器嗡地一声响起来，像个老头清了清嗓子。")
    $ assert renpy.showing("laowu calm"), "laowu calm"
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("她提着一袋苹果，站在门口，没进来。说了一会儿话：早点睡，别总关在屋里，白天出去走走，晒晒太阳；又说她托人问了社区那边有没有什么活动。临走的时候，她把苹果放在鞋柜上，往里看了一眼，说：「你最近是不是又没好好吃饭。」")
    $ assert renpy.showing("shenqing worried"), "shenqing worried"
    $ lw_visual_on_text("「扣子按颜色分。深色的放左边这格，浅色的放右边。别串色。分完再叫我。」")
    $ assert renpy.showing("linxiulan calm"), "linxiulan calm"
    $ lw_visual_on_text("你“嗯”了一声，把红扣子放进左边的格子。林秀兰说：「那就好。手上有事做，人就不容易胡思乱想。」她说完，低头换了线。")
    $ assert renpy.showing("linxiulan soft"), "linxiulan soft"
    $ lw_visual_on_text("你“嗯”了一声，说再想想。她点头：「行。想不明白就别硬想。也不是什么非做不可的事。」")
    $ assert renpy.showing("linxiulan soft"), "linxiulan soft"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_text("“那就好。”姐在那头长长出了一口气，“那姐就放心了。下周姐给你带新被单，啊。”")
    $ assert renpy.showing("shenqing warm"), "shenqing warm"
    $ lw_visual_on_text("你问他。话一出口，你自己先愣了。许野也愣了一下，然后低头笑了笑：“发给我就行。人在不在，手机总是在的。”")
    $ assert renpy.showing("xuye soft"), "xuye soft"
    $ lw_visual_on_text("“吃吧。吃完把门带上。”")
    $ assert renpy.showing("linxiulan soft"), "linxiulan soft"
    $ lw_visual_on_text("“走吧。车不等人。”")
    $ assert renpy.showing("linxiulan calm"), "linxiulan calm"

    # —— 6. 截图：6 张（219～224）——
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("老吴正弯着腰，拖一只湿了半边的蛇皮袋。裤脚卷到膝盖上头，一只脚踩在台阶下的水里，那只搪瓷杯搁在台阶最高一级，还在冒热气。")
    $ lw_visual_on_text("「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」")
    "（D-098 自检 1：3-01 老吴「我就说你今天会来」+ laowu firm 新表情）"
    $ lw_apply_scene_visual("a3_01")
    $ lw_visual_on_text("「早上出门天好。忘了。」")
    "（D-098 自检 2：3-01 老吴忘带伞 + laowu soft）"
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("她提着一袋苹果，站在门口，没进来。说了一会儿话：早点睡，别总关在屋里，白天出去走走，晒晒太阳；又说她托人问了社区那边有没有什么活动。临走的时候，她把苹果放在鞋柜上，往里看了一眼，说：「你最近是不是又没好好吃饭。」")
    "（D-098 自检 3：4-05 姐姐门口 + shenqing worried）"
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("你“嗯”了一声，把红扣子放进左边的格子。林秀兰说：「那就好。手上有事做，人就不容易胡思乱想。」她说完，低头换了线。")
    "（D-098 自检 4：4-05 林秀兰「手上有事做」+ linxiulan soft）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_text("你问他。话一出口，你自己先愣了。许野也愣了一下，然后低头笑了笑：“发给我就行。人在不在，手机总是在的。”")
    "（D-098 自检 5：4-07 许野「发给我就行」+ xuye soft）"
    $ lw_apply_scene_visual("a4_07")
    $ lw_visual_on_text("“走吧。车不等人。”")
    "（D-098 自检 6：4-07 林秀兰送别「车不等人」+ linxiulan calm）"
    $ lw_stop_all_audio()
    return


testcase lw_t83_d098_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d098_start")
    pause 1.0
    $ assert renpy.showing("laowu firm")
    screenshot "219-t83-d098-a301-laowu-firm"
    advance
    pause 0.3
    $ assert renpy.showing("laowu soft")
    screenshot "220-t83-d098-a301-laowu-soft"
    advance
    pause 0.3
    $ assert renpy.showing("shenqing worried")
    screenshot "221-t83-d098-a405-shenqing-worried"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan soft")
    screenshot "222-t83-d098-a405-linxiulan-soft"
    advance
    pause 0.3
    $ assert renpy.showing("xuye soft")
    screenshot "223-t83-d098-a407-xuye-soft"
    advance
    pause 0.3
    $ assert renpy.showing("linxiulan calm")
    screenshot "224-t83-d098-a407-linxiulan-calm"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-099 素材打磨第十九轮自检：5 张专属背景 + 5 段微动循环
# + 6 条高光语音 + 12 条新表情 cue（LW_VISUAL_TEXT_CUES 288 → 300：show 289 / hide 2 / bg 9）
# ===========================================================================
label lw_test_d099_start:
    $ lw_apply_accessibility()
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()

    # —— 1. 计数与可加载 ——
    $ assert len(LW_VISUAL_TEXT_CUES) == 300, len(LW_VISUAL_TEXT_CUES)
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "show") == 289
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "hide") == 2
    $ assert sum(1 for v in LW_VISUAL_TEXT_CUES.values() if v[0] == "bg") == 9
    $ assert len(LW_VOICE_TEXT_CUES) == 121, len(LW_VOICE_TEXT_CUES)
    $ assert len(LW_AUDIO_MIX_DB) == 161, len(LW_AUDIO_MIX_DB)
    $ assert sum(1 for k in LW_AUDIO_MIX_DB if k.startswith("audio/voice/")) == 130
    $ assert len(LW_VISUAL_BG) == 36 and len(set(LW_VISUAL_BG.values())) == 32
    $ assert LW_VISUAL_BG["a2_01"] == "bg_room_night_table"
    $ assert LW_VISUAL_BG["a2_09"] == "bg_room_night_summer"
    $ assert LW_VISUAL_BG["a2_08"] == "bg_room_morning_july"
    $ assert LW_VISUAL_BG["a3_06"] == "bg_dike_morning_receded"
    $ assert LW_VISUAL_BG["a2_06"] == "bg_tailor_afternoon_july"
    $ assert renpy.loadable("images/bg/bg_04g_room_night_table.png")
    $ assert renpy.loadable("images/bg/bg_04h_room_night_summer.png")
    $ assert renpy.loadable("images/bg/bg_04i_room_morning_july.png")
    $ assert renpy.loadable("images/bg/bg_01f_dike_morning_receded.png")
    $ assert renpy.loadable("images/bg/bg_08l_tailor_afternoon_july.png")
    $ assert renpy.loadable("video/bg04g_room_night_table_loop.webm")
    $ assert renpy.loadable("video/bg04h_room_night_summer_loop.webm")
    $ assert renpy.loadable("video/bg04i_room_morning_july_loop.webm")
    $ assert renpy.loadable("video/bg01f_dike_morning_receded_loop.webm")
    $ assert renpy.loadable("video/bg08l_tailor_afternoon_july_loop.webm")
    $ assert all(renpy.loadable(p) for p in LW_VOICE_TEXT_CUES.values())

    # —— 2. 6 条新语音（原文键 + 文件 + 混音数值）——
    $ assert LW_VOICE_TEXT_CUES["老吴接起来，「喂」了一声，仰着头朝楼上喊：「小沈——电话！你姐！」"] == "audio/voice/v_wu_a302_call.mp3"
    $ assert LW_VOICE_TEXT_CUES["「不是头一回了，也不是最后一回。」"] == "audio/voice/v_lin_a304_nottwice.mp3"
    $ assert LW_VOICE_TEXT_CUES["「下回别自己动剪子。衣裳不比别的，剪错了，接不回去。」"] == "audio/voice/v_lin_a105_scissors.mp3"
    $ assert LW_VOICE_TEXT_CUES["「你先吃饭。」她说，「姐不问了。今天不问。」"] == "audio/voice/v_shen_a307_firsteat.mp3"
    $ assert LW_VOICE_TEXT_CUES["「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」"] == "audio/voice/v_xu_a104_autumn.mp3"
    $ assert LW_VOICE_TEXT_CUES["「哟，藏经阁肯下来了。」"] == "audio/voice/v_xu_a204_archives.mp3"
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_wu_a302_call.mp3"] == 2.0
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_lin_a304_nottwice.mp3"] == 1.5
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_lin_a105_scissors.mp3"] == 2.9
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_shen_a307_firsteat.mp3"] == 0.4
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_xu_a104_autumn.mp3"] == 0.3
    $ assert LW_AUDIO_MIX_DB["audio/voice/v_xu_a204_archives.mp3"] == 2.2

    # —— 3. 6 条新语音触发 ——
    $ lw_stop_voice()
    $ lw_voice_on_text("老吴接起来，「喂」了一声，仰着头朝楼上喊：「小沈——电话！你姐！」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_wu_a302_call.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「不是头一回了，也不是最后一回。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a304_nottwice.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「下回别自己动剪子。衣裳不比别的，剪错了，接不回去。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_lin_a105_scissors.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「你先吃饭。」她说，「姐不问了。今天不问。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_shen_a307_firsteat.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a104_autumn.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()
    $ lw_voice_on_text("「哟，藏经阁肯下来了。」")
    $ assert renpy.music.get_playing(channel="voice_ai") == "audio/voice/v_xu_a204_archives.mp3", renpy.music.get_playing(channel="voice_ai")
    $ lw_stop_voice()

    # —— 4. 12 条新表情 cue ——
    $ assert LW_VISUAL_TEXT_CUES["「秀兰的手艺。」她点点头，像在夸自家的东西。"] == ("show", "linxiulan smile")
    $ assert LW_VISUAL_TEXT_CUES["「进来。帮我把这筐扣子分了。」"] == ("show", "linxiulan calm")
    $ assert LW_VISUAL_TEXT_CUES["「好不好的，我不也这么过了这些年。」"] == ("show", "linxiulan calm")
    $ assert LW_VISUAL_TEXT_CUES["「我就想，开半天也是开。开半天，下午回去躺着，谁也不欠谁的。」"] == ("show", "linxiulan soft")
    $ assert LW_VISUAL_TEXT_CUES["「姐不知道该怎么接你这句话。」她说，「姐想了两个月，就想着把这张表再画细一点。这一层，姐没想到。」"] == ("show", "shenqing hurt")
    $ assert LW_VISUAL_TEXT_CUES["「你听姐说——」话到嘴边，她自己先顿住了，摆了摆手，「你看，又来了。姐不说了。」"] == ("show", "shenqing worried")
    $ assert LW_VISUAL_TEXT_CUES["「姐就不进去了。」她退后半步，「被单你记得铺上。窗户别老关着，太阳好的时候开一开。」"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」"] == ("show", "shenqing warm")
    $ assert LW_VISUAL_TEXT_CUES["「说了付过了。」他把盒子往你手里一塞，「下次你买，买两份。」"] == ("show", "xuye smile")
    $ assert LW_VISUAL_TEXT_CUES["「台阶滑。回去慢点。」"] == ("show", "xuye soft")
    $ assert LW_VISUAL_TEXT_CUES["「字面意思。」他清了清嗓子，「以后每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」"] == ("show", "xuye soft")
    $ assert LW_VISUAL_TEXT_CUES["「成。」他把嘴里的东西咽下去，「那就这么说定了。」"] == ("show", "xuye firm")

    # —— 5. 新背景映射 / 换景行为 ——
    $ lw_apply_scene_visual("a2_01")
    $ assert renpy.showing("bg_room_night_table")
    $ lw_apply_scene_visual("a2_09")
    $ assert renpy.showing("bg_room_night_summer")
    $ lw_swap_bg("bg_room_night")
    $ lw_visual_on_label("ink_a2_09_w_none")
    $ assert renpy.showing("bg_room_night_summer") and not renpy.showing("shenqing") and not renpy.showing("linxiulan")
    $ lw_apply_scene_visual("a2_08")
    $ lw_visual_on_label("ink_a2_08_saw_table")
    $ assert renpy.showing("bg_room_morning_july") and renpy.showing("shenqing worried")
    $ lw_apply_scene_visual("a3_06")
    $ lw_visual_on_label("ink_a3_06_dike")
    $ assert renpy.showing("bg_dike_morning_receded")
    $ lw_apply_scene_visual("a2_06")
    $ lw_visual_on_label("ink_a2_06_scene_start")
    $ assert renpy.showing("bg_tailor_afternoon_july") and renpy.showing("linxiulan calm")

    # —— 6. 表情 cue 行为 ——
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_text("「秀兰的手艺。」她点点头，像在夸自家的东西。")
    $ assert renpy.showing("linxiulan smile")
    $ lw_apply_scene_visual("a2_06")
    $ lw_visual_on_label("ink_a2_06_scene_start")
    $ lw_visual_on_text("「好不好的，我不也这么过了这些年。」")
    $ assert renpy.showing("linxiulan calm")
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「你听姐说——」话到嘴边，她自己先顿住了，摆了摆手，「你看，又来了。姐不说了。」")
    $ assert renpy.showing("shenqing worried")
    $ lw_visual_on_text("「姐就不进去了。」她退后半步，「被单你记得铺上。窗户别老关着，太阳好的时候开一开。」")
    $ assert renpy.showing("shenqing warm")
    $ lw_apply_scene_visual("a4_05")
    $ lw_visual_on_text("「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」")
    $ assert renpy.showing("shenqing warm")
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「字面意思。」他清了清嗓子，「以后每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」")
    $ assert renpy.showing("xuye soft")
    $ lw_visual_on_text("「成。」他把嘴里的东西咽下去，「那就这么说定了。」")
    $ assert renpy.showing("xuye firm")
    $ lw_apply_scene_visual("a1_04")
    $ lw_visual_on_text("「说了付过了。」他把盒子往你手里一塞，「下次你买，买两份。」")
    $ assert renpy.showing("xuye smile")
    $ lw_apply_scene_visual("a3_03")
    $ lw_visual_on_text("「台阶滑。回去慢点。」")
    $ assert renpy.showing("xuye soft")

    # —— 7. 截图：10 张（225～234）——
    $ lw_apply_scene_visual("a2_01")
    "（D-099 自检 1：2-01 单间夜·床头方格表 新背景）"
    $ lw_apply_scene_visual("a2_09")
    "（D-099 自检 2：2-09 单间盛夏夜·开窗台扇 新背景）"
    $ lw_apply_scene_visual("a2_08")
    $ lw_show_sprite("shenqing worried")
    "（D-099 自检 3：2-08 单间七月上午 + 姐姐 worried 新背景）"
    $ lw_apply_scene_visual("a3_06")
    $ lw_visual_on_label("ink_a3_06_dike")
    "（D-099 自检 4：3-06 安澜堤退水清晨·水尺泥线 新背景）"
    $ lw_apply_scene_visual("a2_06")
    $ lw_visual_on_label("ink_a2_06_scene_start")
    "（D-099 自检 5：2-06 裁缝铺七月午后 + 林秀兰 calm 新背景）"
    $ lw_apply_scene_visual("a1_05")
    $ lw_visual_on_text("「秀兰的手艺。」她点点头，像在夸自家的东西。")
    "（D-099 自检 6：1-05 林秀兰「秀兰的手艺」+ smile）"
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「你听姐说——」话到嘴边，她自己先顿住了，摆了摆手，「你看，又来了。姐不说了。」")
    "（D-099 自检 7：4-03 沈青收住话头 + worried）"
    $ lw_apply_scene_visual("a4_03")
    $ lw_visual_on_text("「姐就不进去了。」她退后半步，「被单你记得铺上。窗户别老关着，太阳好的时候开一开。」")
    "（D-099 自检 8：4-03 沈青门口叮嘱 + warm）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「字面意思。」他清了清嗓子，「以后每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」")
    "（D-099 自检 9：4-02 许野约定说明 + soft）"
    $ lw_apply_scene_visual("a4_02")
    $ lw_visual_on_text("「成。」他把嘴里的东西咽下去，「那就这么说定了。」")
    "（D-099 自检 10：4-02 许野拍板约定 + firm）"
    $ lw_stop_all_audio()
    return


testcase lw_t84_d099_polish:
    $ _test.transition_timeout = 0.05
    pause 1.5
    run Start("lw_test_d099_start")
    pause 1.2
    $ assert renpy.showing("bg_room_night_table")
    screenshot "225-t84-d099-a201-room-night-table"
    advance
    pause 0.6
    $ assert renpy.showing("bg_room_night_summer")
    screenshot "226-t84-d099-a209-room-night-summer"
    advance
    pause 0.6
    $ assert renpy.showing("bg_room_morning_july") and renpy.showing("shenqing worried")
    screenshot "227-t84-d099-a208-room-morning-july"
    advance
    pause 0.6
    $ assert renpy.showing("bg_dike_morning_receded")
    screenshot "228-t84-d099-a306-dike-receded"
    advance
    pause 0.6
    $ assert renpy.showing("bg_tailor_afternoon_july") and renpy.showing("linxiulan calm")
    screenshot "229-t84-d099-a206-tailor-july"
    advance
    pause 0.5
    $ assert renpy.showing("linxiulan smile")
    screenshot "230-t84-d099-a105-linxiulan-smile"
    advance
    pause 0.5
    $ assert renpy.showing("shenqing worried")
    screenshot "231-t84-d099-a403-shenqing-worried"
    advance
    pause 0.5
    $ assert renpy.showing("shenqing warm")
    screenshot "232-t84-d099-a403-shenqing-warm"
    advance
    pause 0.5
    $ assert renpy.showing("xuye soft")
    screenshot "233-t84-d099-a402-xuye-soft"
    advance
    pause 0.5
    $ assert renpy.showing("xuye firm")
    screenshot "234-t84-d099-a402-xuye-firm"
    advance until screen "main_menu" timeout 120
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True


# ===========================================================================
# D-110 前引 0-00《四样东西》与人物介绍过场
#   1) 数据：五个人的卡都在，五张静物可加载；0-00 已注册为阅读场景（零变量）
#   2) 入口：开始 → L1 总警告 → 前引标题卡 → 前引正文（选项）→ 人物卡（可翻页）→ 章节卡
#   3) 跳过：设置关闭时，开始 → 总警告 → 章节卡（不出现前引与人物卡）
# ===========================================================================
label lw_test_d110_data:
    $ assert len(LW_CAST) == 5, len(LW_CAST)
    $ assert [c["name"] for c in LW_CAST] == ["沈禾", "沈青", "许野", "林秀兰", "老吴"], [c["name"] for c in LW_CAST]
    $ assert [c["tag"] for c in LW_CAST] == ["你", "姐姐", "对门", "堤下街", "图书馆"], [c["tag"] for c in LW_CAST]
    $ assert all(c["object"] and c["body"] and c["quote"] for c in LW_CAST)
    $ assert all(renpy.loadable(c["image"]) for c in LW_CAST)
    # D-111：四张卡各配一句语音（沈禾保持无声：她的声音由玩家念）
    $ assert LW_CAST[0]["voice"] is None
    $ assert all(c["voice"] and renpy.loadable(c["voice"]) for c in LW_CAST[1:]), [c["voice"] for c in LW_CAST]
    $ assert len({c["voice"] for c in LW_CAST[1:]}) == 4
    # 人物卡不出现数值化 / 医学化措辞
    $ assert not any(("好感" in c["body"] or "理智" in c["body"] or "病情" in c["body"] or "症状" in c["body"]) for c in LW_CAST)
    # 0-00 已注册（前引不在 33 场景表内，所以只查 ink 入口与背景映射）
    $ assert LW_VISUAL_BG["p_00"] == "bg_room_night"
    $ assert renpy.has_label("ink_p_00_entry")
    $ assert renpy.has_label("ink_p_00_scene_start")
    $ assert renpy.has_label("ink_p_00_end_scene")
    return

testcase lw_t85_d110_prologue_cast:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_reduce_motion = False
    $ persistent.lw_show_cast_intro = True
    $ persistent.lw_draft_audio = True
    $ persistent.lw_draft_voice = True
    $ lw_apply_accessibility()
    run Start("lw_test_d110_data")
    pause 1.0
    pause 1.2
    assert screen "main_menu"
    click "开始"
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 0.8
    assert screen "lw_prologue_title"
    screenshot "235-t85-prologue-title"
    click "进入"
    pause 1.0
    $ assert not renpy.get_screen("lw_prologue_title")
    $ assert renpy.showing("bg_room_night")
    advance
    pause 0.4
    screenshot "236-t85-prologue-text"
    advance until screen "choice" timeout 30
    pause 0.3
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0 and inkv_exposure_B == 0
    screenshot "237-t85-prologue-choice"
    click "先摸最近的那样"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "翻过来"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "把胎拎起来看看"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "打开看看"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "往前翻"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "抽出来"
    pause 0.4
    advance until screen "choice" timeout 30
    pause 0.3
    click "摆成一排"
    pause 0.5
    advance until screen "lw_cast_intro" timeout 40
    pause 1.7
    assert screen "lw_cast_intro"
    $ assert inkv_maintenance == 2 and inkv_exposure_A == 0 and inkv_exposure_B == 0 and inkv_exposure_C == 0
    screenshot "238-t85-cast-1-shen"
    click "下一个"
    pause 1.7
    screenshot "239-t85-cast-2-shenqing"
    click "下一个"
    pause 1.7
    $ assert persistent.lw_reduce_motion == False
    screenshot "240-t85-cast-3-xuye"
    click "下一个"
    pause 1.7
    screenshot "241-t85-cast-4-linxiulan"
    click "下一个"
    pause 1.7
    screenshot "242-t85-cast-5-laowu"
    $ assert not renpy.get_screen("lw_chapter_card")
    click "开始"
    pause 0.8
    assert screen "lw_chapter_card"
    screenshot "243-t85-chapter-card-after-cast"


testcase lw_t86_d110_cast_skip_and_menu:
    $ _test.transition_timeout = 0.05
    $ persistent.lw_cw04_mode = "play"
    $ persistent.lw_prompt_cards = True
    $ persistent.lw_timeout_skip = False
    $ persistent.lw_reduce_motion = True
    $ persistent.lw_show_cast_intro = False
    $ lw_apply_accessibility()
    pause 1.5
    assert screen "main_menu"
    screenshot "244-t86-main-menu-with-cast-entry"
    # 1) 主菜单「人物」入口：设置关掉也仍然可以重看；减少动效时用静帧
    click "人物"
    pause 0.8
    $ assert renpy.get_screen("lw_cast_intro")
    screenshot "245-t86-cast-from-menu"
    click "下一个"
    pause 0.4
    $ assert renpy.get_screen("lw_cast_intro")
    screenshot "246-t86-cast-from-menu-2"
    click "关闭"
    pause 0.6
    $ assert not renpy.get_screen("lw_cast_intro")
    # 2) 设置关闭时：开始 → 总警告 → 章节卡（不出现前引与人物卡）
    click "开始"
    pause 0.8
    assert screen "lw_cw_intro"
    click "我准备好了，开始"
    pause 1.0
    $ assert not renpy.get_screen("lw_prologue_title")
    assert screen "lw_chapter_card"
    screenshot "247-t86-no-preintro-chapter-card"
    # 复位
    $ persistent.lw_show_cast_intro = True
    $ persistent.lw_reduce_motion = True
    $ lw_apply_accessibility()

