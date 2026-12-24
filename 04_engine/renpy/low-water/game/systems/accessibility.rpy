# 《低水位》无障碍与阅读设置 —— Phase 7 原型实现（最小子集）
# 依据：00_docs/accessibility-spec.md（SET-01~SET-19；原型实现标注见 00_docs/phase7-report.md）
# 设置即时生效、自动保存（persistent），无需重启。

init -5 python:
    LW_SETTING_DEFAULTS = {
        "lw_font_scale": 100,        # SET-03 字号：100 / 125 / 150 / 175
        "lw_line_spacing": 1.6,      # SET-04 行距：1.4 / 1.6 / 1.8
        "lw_font_choice": "sans",    # SET-05 字体：sans 默认黑体 / serif 易读宋体
        "lw_text_speed": 40,         # SET-01 文字速度 cps：15 / 25 / 40 / 60 / 90 / 0(立即)
        "lw_auto_forward": 0,        # SET-02 自动推进：0 关 / 1 慢 / 2 中 / 3 快
        "lw_reduce_motion": True,    # SET-07 减少动效（默认开）
        "lw_skip_enabled": False,    # SET-12 跳过已读（默认关）
        "lw_cw02_allow_play": False, # SET-13 CW-02：默认不允许播放
        "lw_cw02_summary": True,     # SET-13 CW-02：跳过时显示摘要
        "lw_cw04_mode": "play",      # SET-13 CW-04：play / skip_summary / skip_no_summary
        "lw_prompt_cards": True,     # SET-14 场景前提示卡（CW-04 等；CW-02 不可关）
        "lw_timeout_skip": False,    # SET-15 提示卡 15 秒超时自动跳过（默认关）
        "lw_note_auto": True,        # SET-20「此刻手记」词条变化时自动翻开 1.6 秒（D-045；可关）
        "lw_show_cast_intro": True,  # SET-23 开始前播放前引《四样东西》与人物介绍（D-110；可关，主菜单仍可重看）
        "lw_draft_audio": True,      # SET-21 音乐/环境/音效草稿（AI 生成 · 临时资产，D-055 / D-060 / D-069）：开 / 关（全程可无声）
        "lw_draft_voice": True,      # SET-22 角色语音草稿（AI 合成音色 · 临时资产，D-069）：开 / 关（关闭不影响字幕）
        "lw_dev_panel": False,       # F9 调试面板开关（仅开发版可用）
    }

    for _k, _v in LW_SETTING_DEFAULTS.items():
        if getattr(persistent, _k, None) is None:
            setattr(persistent, _k, _v)

init python:

    def lw_apply_accessibility():
        """把当前设置应用到 Ren'Py 的样式与偏好上（即时生效）。"""
        scale = persistent.lw_font_scale / 100.0
        base = 24

        # 字号 & 行距（对话正文、选项文字）
        style.say_dialogue.size = int(round(base * scale))
        style.say_dialogue.line_spacing = int(round(base * scale * (persistent.lw_line_spacing - 1.2)))
        style.lw_choice_text.size = int(round(base * scale))

        # 字体
        if persistent.lw_font_choice == "serif":
            f = "fonts/NotoSerifSC-Regular.otf"
        else:
            f = "fonts/SourceHanSansCN-Regular.otf"
        style.say_dialogue.font = f
        style.lw_choice_text.font = f

        # 历史记录（D-074）：标题与正文跟随阅读字号 / 字体 / 行距，避免大字号玩家在历史屏掉回小字
        style.history_text.font = f
        style.history_text.size = int(round(base * scale))
        style.history_text.line_spacing = int(round(base * scale * (persistent.lw_line_spacing - 1.2)))
        style.history_name_text.font = f
        style.history_name_text.size = int(round(20 * scale))

        # 「此刻手记」自由输入框（D-045）：字号 / 字体随全局设置
        style.lw_note_input.font = f
        style.lw_note_input.size = int(round(22 * scale))

        # 文字速度
        preferences.text_cps = int(persistent.lw_text_speed)

        # 自动推进（关 / 慢 / 中 / 快）
        afm_table = {0: None, 1: 22, 2: 15, 3: 8}
        afm = afm_table.get(int(persistent.lw_auto_forward), None)
        if afm is None:
            preferences.afm_enable = False
        else:
            preferences.afm_enable = True
            preferences.afm_time = afm

        # 跳过已读（默认关：关闭时禁止快进；开启时只跳已读）
        config.allow_skipping = bool(persistent.lw_skip_enabled)
        preferences.skip_unseen = False

        # 减少动效
        if persistent.lw_reduce_motion:
            config.enter_transition = None
            config.exit_transition = None
            config.intra_transition = None
            config.after_load_transition = None
            config.end_game_transition = None
            config.window_show_transition = None
            config.window_hide_transition = None
        else:
            config.enter_transition = Dissolve(0.2)
            config.exit_transition = Dissolve(0.2)
            config.intra_transition = Dissolve(0.2)
            config.after_load_transition = None
            config.end_game_transition = None
            config.window_show_transition = Dissolve(0.2)
            config.window_hide_transition = Dissolve(0.2)

        # 关键：命名样式在 init 之后被修改后必须 rebuild 才会生效（官方文档 style.rebuild）。
        style.rebuild()

        # 音频草稿开关（D-055 / D-069）：关闭时立刻停掉草稿音乐/环境/音效；开启后在下一场景切换处恢复。
        if not bool(getattr(persistent, "lw_draft_audio", True)):
            try:
                lw_stop_draft_audio(fadeout=0.0)
            except Exception:
                pass
        # 角色语音草稿开关（D-069）：关闭时立刻停掉当前语音；不影响字幕与叙事。
        if not bool(getattr(persistent, "lw_draft_voice", True)):
            try:
                lw_stop_voice(fadeout=0.0)
            except Exception:
                pass

    def lw_all_muted():
        """PB-10 一键静音（D-072）：当前是否所有混音器（含主音量）都已静音。"""
        try:
            mixers = list(_preferences.get_all_mixers()) + ["main"]
            return all(_preferences.get_mute(m) for m in mixers)
        except Exception:
            return False

    def lw_toggle_all_mute():
        """PB-10 一键静音：切换全部混音器静音（不改变音量条数值、不改变草稿开关）。"""
        try:
            mixers = list(_preferences.get_all_mixers()) + ["main"]
            target = not all(_preferences.get_mute(m) for m in mixers)
            for m in mixers:
                _preferences.set_mute(m, target)
        except Exception:
            pass
        renpy.restart_interaction()

    def lw_apply_on_start():
        lw_apply_accessibility()

    config.start_callbacks.append(lw_apply_on_start)
    config.after_load_callbacks.append(lw_apply_on_start)


# ---------------------------------------------------------------------------
# 设置界面（阅读 + 内容与安全）—— 主菜单 / 游戏菜单 / 提示卡均可打开
# ---------------------------------------------------------------------------
screen lw_opt_row(title, options, field):
    hbox:
        spacing 10
        text title size 23 color LW_INK min_width 230
        for opt_label, opt_value in options:
            $ _is_cur = (getattr(persistent, field) == opt_value)
            textbutton opt_label action [SetField(persistent, field, opt_value), Function(lw_apply_accessibility)] style "lw_small_button" selected _is_cur


screen lw_settings():

    modal True
    zorder 210

    add Solid("#00000088")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1080
        ysize 668
        background Solid(LW_PAPER)
        padding (40, 28, 40, 22)

        vbox:
            spacing 10

            text "阅读与内容设置" size 34 font LW_FONT_SERIF color LW_INK

            viewport:
                xsize 1000
                ysize 468
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 14
                    xsize 960

                    text "阅读" size 26 color LW_ACCENT

                    use lw_opt_row("字号", [("100%", 100), ("125%", 125), ("150%", 150), ("175%", 175)], "lw_font_scale")
                    use lw_opt_row("行距", [("1.4", 1.4), ("1.6", 1.6), ("1.8", 1.8)], "lw_line_spacing")
                    use lw_opt_row("字体", [("黑体（默认）", "sans"), ("宋体（易读）", "serif")], "lw_font_choice")
                    use lw_opt_row("文字速度", [("很慢", 15), ("慢", 25), ("中", 40), ("快", 60), ("很快", 90), ("立即显示", 0)], "lw_text_speed")
                    use lw_opt_row("自动推进", [("关", 0), ("慢", 1), ("中", 2), ("快", 3)], "lw_auto_forward")
                    use lw_opt_row("跳过已读文本", [("开", True), ("关", False)], "lw_skip_enabled")
                    use lw_opt_row("「此刻」手记自动翻开", [("开", True), ("关", False)], "lw_note_auto")
                    use lw_opt_row("开始前播放前引与人物介绍", [("开", True), ("关", False)], "lw_show_cast_intro")

                    text "画面与声音" size 26 color LW_ACCENT

                    use lw_opt_row("减少动效", [("开", True), ("关", False)], "lw_reduce_motion")

                    hbox:
                        spacing 10
                        text "主音量" size 23 color LW_INK min_width 230
                        bar value Preference("main volume") xsize 400 yalign 0.5
                    hbox:
                        spacing 10
                        text "音乐（BGM）" size 23 color LW_INK min_width 230
                        bar value Preference("music volume") xsize 400 yalign 0.5
                    hbox:
                        spacing 10
                        text "音效（SFX）" size 23 color LW_INK min_width 230
                        bar value Preference("sound volume") xsize 400 yalign 0.5
                    hbox:
                        spacing 10
                        text "语音（配音）" size 23 color LW_INK min_width 230
                        bar value Preference("voice volume") xsize 400 yalign 0.5
                    use lw_opt_row("音乐 / 环境 / 音效草稿（AI 生成 · 临时资产）", [("播放", True), ("关闭", False)], "lw_draft_audio")
                    use lw_opt_row("角色语音草稿（AI 合成音色 · 临时资产）", [("播放", True), ("关闭", False)], "lw_draft_voice")
                    text "说明：本试玩版美术、音频与配音均为 AI 生成（demo 临时资产）；后续打磨逐步替换。语音关闭后不影响字幕与流程。" size 19 color LW_INK_SOFT

                    text "内容与安全" size 26 color LW_ACCENT

                    vbox:
                        spacing 6
                        text "CW-02 自伤 / 自杀意念提及" size 23 color LW_INK
                        hbox:
                            spacing 10
                            textbutton "默认：跳过并显示摘要" action [SetField(persistent, "lw_cw02_allow_play", False), SetField(persistent, "lw_cw02_summary", True), Function(lw_apply_accessibility)] style "lw_small_button" selected (not persistent.lw_cw02_allow_play and persistent.lw_cw02_summary)
                            textbutton "允许播放（仍会先询问）" action [SetField(persistent, "lw_cw02_allow_play", True), SetField(persistent, "lw_cw02_summary", True), Function(lw_apply_accessibility)] style "lw_small_button" selected (persistent.lw_cw02_allow_play)
                            textbutton "跳过且不看摘要" action [SetField(persistent, "lw_cw02_allow_play", False), SetField(persistent, "lw_cw02_summary", False), Function(lw_apply_accessibility)] style "lw_small_button" selected (not persistent.lw_cw02_allow_play and not persistent.lw_cw02_summary)

                    use lw_opt_row("CW-04 关系中的不理解与言语压力", [("播放（提问示卡）", "play"), ("跳过并显示摘要", "skip_summary"), ("跳过不看摘要", "skip_no_summary")], "lw_cw04_mode")

                    use lw_opt_row("场景前提示卡（CW-04 等）", [("开", True), ("关", False)], "lw_prompt_cards")
                    use lw_opt_row("提示卡 15 秒超时自动跳过", [("开", True), ("关", False)], "lw_timeout_skip")

                    null height 4
                    text "提示：CW-02 的场前提示卡不可关闭；跳过任何场景都不会改变状态、影响结局或被记录。" size 19 color LW_INK_SOFT
                    text "本原型只实现上列项目；未列出的项目（背景不透明度、减少突发音效、读屏 TTS、改键、章节选择等）见 00_docs/accessibility-spec.md，留待全量首版。" size 19 color LW_INK_SOFT

                    textbutton "查看完整内容清单" action Show("lw_cw_list") style "lw_small_button" text_size 20
                    textbutton "求助资源" action Show("lw_resources") style "lw_small_button" text_size 20

            hbox:
                spacing 20
                textbutton "返回" action Hide("lw_settings") style "lw_button"


# ---------------------------------------------------------------------------
# 「我现在需要离开」：平静的静态画面，停止全部剧情声音，不问原因、不弹确认
# ---------------------------------------------------------------------------
screen lw_leave():

    modal True
    zorder 300

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 24
        xsize 920

        text "你停下来了。" size 46 font LW_FONT_SERIF color LW_INK xalign 0.5
        text "这里很安静。你可以回到标题，也可以退出游戏。故事还在原地，没有少掉什么。" size 24 color LW_INK_SOFT xalign 0.5

        null height 8

        textbutton "返回标题" action MainMenu(confirm=False) style "lw_button" xalign 0.5
        textbutton "退出游戏" action Quit(confirm=False) style "lw_button" xalign 0.5
        textbutton "继续刚才的地方" action Hide("lw_leave") style "lw_button" xalign 0.5