# 《低水位》正式剧本试读流程（Phase 7.2 交互接入：第一幕 → 第四幕 4-08，共 33 场景 / 7 结局）
# 画面（D-056 / D-068 / D-069 / D-072）：试读进入场景时调用 lw_apply_scene_visual(key)；多背景、微动循环、林秀兰 / 许野 / 沈青立绘按剧情节点显示。
# 数据来源：01_narrative/ink/act1、act2、act3、act4（经 04_engine/tools/ink_build.mjs 转换 → game/ink_generated/）
# 入口：主菜单「开始」→ Start() → label start → jump lw_reading_start（D-084）
# 说明：本流程不改变既有原型入口（Start() → label start → 1-03 + CW-02 演示）；两者共用 L1 总警告与设置。
# CW 规则与 content-warning-plan.md 一致：
#   · CW-04 场景：遵循 lw_cw04_mode（play / skip_summary / skip_no_summary）；提示卡受 lw_prompt_cards 控制。
#   · CW-03 场景：默认正常播放，提示卡受 lw_prompt_cards 控制；可在提示卡处跳过一次（看摘要）。
#   · CW-07 场景（2-07、3-03）：提示卡受 lw_prompt_cards 控制，跳过一次只看摘要（提示卡模板 A）。
#   · 第三幕 3-02《占线》（CW-01 + CW-04）：按 CW-04 的 lw_cw04_mode 三档处理；选项收缩由 ink 状态决定，与是否跳过无关。
#   · 第三幕 3-03《四天》（CW-01 + CW-07）：按 CW-07 处理——提示卡模板 A，可跳过一次只看摘要；
#     选项收缩（exposure_B / maintenance）与结算由 ink 状态决定，与是否跳过无关。
#   · 第三幕 3-04《关着的门》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-044）。
#   · 第三幕 3-05《巡堤》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-051）。
#   · 第三幕 3-06《水退了》（[S]，仅 CW-01 基本质地）：直接播放，不弹提示卡（D-053）。
#   · 没有 CW-03/04/07 的场景（仅 CW-01 基本质地）：直接播放，不弹提示卡。
#   · 第三幕 3-08《坐在堤上的人》（CW-01 + CW-02，模板 B）：默认跳过并显示摘要（不经过原文）；
#     只有设置中允许播放（lw_cw02_allow_play=True）才会出现“播放这段”；两路径零变量差异，仅 flag_cwc02_played 不同。
#   · 第三幕 3-09《最低的一格》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-062）；W-2 四选项 + 6 处微选项 + 手记 + note_self，
#     幕末锁 main_line（隐藏变量，不显示）。
#   · 第四幕 4-01《木牌》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-064）；按 main_line 在铺子门口切换来意变体，
#     2 主选项（留下分扣子→place+1 / 坐一会儿就走→无变化）+ 6 处微选项 + 手记 + note_self；保持 bg paper 无立绘。
#   · 第四幕 4-02《十点前》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-067）；main_line == "B" 完整展开（3 主选项：
#     ①约定“每天十点前发个‘在’字” → place+1 / ②“我可能记不住。” / ③“一路顺风。” → 无变化；6 处微选项 + 手记 + note_self）；
#     其他主线（A / C / 空）为简略背景场景（无主选项、零变量、2 处微选项 + 手记）；保持 bg paper 无立绘。
#   · 第四幕 4-03《一床被单》（CW-01 + CW-04）：按 CW-04 的 lw_cw04_mode 三档处理；main_line == "A" 完整展开
#     （3 主选项：①开门并说“今天别收我屋子” → exposure_A+1 / ②“……也还好。” / ③不开门隔门说“我没事” → maintenance+1；
#     6 处微选项 + 手记 + note_self；沈青立绘 worried / warm 按节点显示，③不开门保持纸面）；
#     其他主线（B / C / 空）为简略背景场景（无主选项、零变量、3 处微选项 + 手记；n_door 显示沈青 worried）。
#   · 第四幕 4-04《工作台》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-069）；main_line == "C" 完整展开
#     （C-3 主选择：①“我想接。一周来三天行吗？”需 place >= 1 或 exposure_C >= 2，达标 → flag_c3_took=true、place+1（clamp 2）；
#      不达标原位收缩；②“我想想。”/ ③“我不行。”无变化；6 处微选项 + 手记 + note_self；工作台微动背景 + 林秀兰立绘）；
#     其他主线（A / B / 空）为简略背景场景（n_arrive → n_back，无主选项、零变量、4 处微选项 + 手记）。
#   · 第四幕 4-05《接住 / 没有发生》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-071）；E-0 触发点——入口按
#     main_line 与该线 accuracy==2 / exposure==3 / maintenance<=2 + 入口旗标（flag_a3_open / flag_b2_pact / flag_c3_took）判定：
#     满足 → 该线接住版（e0_tail=A/B/C、flag_e0_happened=true）；否则 → 该线 X 版（e0_tail=X）。4-05 内不改任何叙事轴；
#     每变体 1 次零变量“回应选择” + 接住版 4 处 / X 版 2 处微选项 + 3 组手记 + note_self。
#   · 第四幕 4-06《泥线》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-072）；4-05 之后回到安澜堤水尺，只读不改任何轴；
#     按 maintenance / place / flag_e0_happened + e0_tail / main_line + 入口旗标 / note_self 产生变体；3 组手记 + 3 处微选项 + 1 次零变量三选一回应。
#   · 第四幕 4-07《后来的事》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-072）；按 4-05 旗标与主线只读路由 7 个结局
#     （E-0《对的那句》三尾版、E-A1/A2、E-B1/B2、E-C1/C2），写 ending_id / ending_tail 供结局卡读取；每个结局 3 组手记 + 2 处微选项。
#   · 第四幕 4-08《水位》（仅 CW-01 基本质地）：直接播放，不弹提示卡（D-072）；按 ending_id 三段收束 + 片尾字幕 + 求助资源指引；
#     末尾回到试读结束屏（提供「求助资源」按钮）。
#   · 跳过任何场景都只换一句摘要，不改变 ink 变量（与播放路径共用同一入口之后的变量状态为零）。

define LW_READING_SCENES = [
    {"key": "a1_01", "title": "1-01 水位标尺", "cw": ["01"]},
    {"key": "a1_02", "title": "1-02 索书号", "cw": ["01"]},
    {"key": "a1_04", "title": "1-04 巷口", "cw": ["01"]},
    {"key": "a1_05", "title": "1-05 下周三", "cw": ["01"]},
    {
        "key": "a1_06", "title": "1-06 周日的饭", "cw": ["01", "04"],
        "desc": "关系里的催促、否定与条件式的关心：姐姐一家围在饭桌旁，说起作息表、复诊，和“你只要按表来”。",
        "summary": "周日的饭桌上，姐姐说起那张作息表和复诊的事。你给出了自己的回答。",
    },
    {"key": "a1_07", "title": "1-07 退水的滩涂", "cw": ["01"]},
    {"key": "a1_08", "title": "1-08 第一格", "cw": ["01"]},
    {
        "key": "a2_01", "title": "2-01 表", "cw": ["01", "04"],
        "desc": "关系里的催促与条件式的关心：姐姐在微信里追问那张表今天完成了没有。",
        "summary": "周三晚上，姐姐发消息问表上的勾。你回了消息。",
    },
    {
        "key": "a2_02", "title": "2-02 改裤脚", "cw": ["01", "03"],
        "desc": "用药与就医（只作背景提及：明天上午的复诊，不含药名与诊室细节），以及裁缝铺里的一次邀请。",
        "summary": "秀兰裁缝铺里，林秀兰给了你十五块钱工钱，问你明天上午来不来。",
    },
    {
        "key": "a2_03", "title": "2-03 梅雨", "cw": ["01", "04"],
        "desc": "梅雨天里，姐姐一天打来三通电话：问伞、问表、问“今天怎么样”。",
        "summary": "梅雨下了三天。姐姐打了三通电话，你告诉她表上的勾打了。",
    },
    {"key": "a2_04", "title": "2-04 外号", "cw": ["01"]},
    {
        "key": "a2_05", "title": "2-05 家宴", "cw": ["01", "04"],
        "desc": "家宴上，姐姐当着全家人说“小禾最近好多了，每天都按表来”。",
        "summary": "周日家宴，姐姐当众说“小禾最近好多了”。饭桌上，所有人都在看你。",
    },
    {"key": "a2_06", "title": "2-06 灰线", "cw": ["01"]},
    {
        "key": "a2_07", "title": "2-07 两点十七分", "cw": ["01", "07"],
        "desc": "关系依赖与共同消耗：两个人一起把白天过成了夜里——不是谁拉谁，是谁也没有开口说要停。",
        "summary": "凌晨两点十七分，你下楼坐到许野门口的小板凳上。他一边修车，一边随口说了句“你最近白天就不怎么出门了哈”。你听进去了。",
    },
    {
        "key": "a2_08", "title": "2-08 提前的勾", "cw": ["01", "04"],
        "desc": "关系里的催促、条件式的关心与不理解：姐姐没打招呼来换被单，在床边看见了床头墙上的那张表。",
        "summary": "周六上午，姐姐提着排骨和被单来了，看见了床头墙上的那张表。你给了她一个回答。",
    },
    {"key": "a2_09", "title": "2-09 蝉", "cw": ["01"]},
    {"key": "a3_01", "title": "3-01 涨水", "cw": ["01"]},
    {
        "key": "a3_02", "title": "3-02 占线", "cw": ["01", "04"],
        "desc": "关系里的催促与条件式的关心：涨水的第四天，姐姐从早到晚打来四通电话，问水、问饭、问“你今天到底怎么样”。",
        "summary": "涨水的第四天，姐姐打来四通电话。你回了几句话，自己都记不清是哪几句。",
    },
    {
        "key": "a3_03", "title": "3-03 四天", "cw": ["01", "07"],
        "desc": "关系依赖与共同消耗：雨连着下了四天，你们在一个屋里把白天和黑夜一起过没了——没有谁拉谁，只是谁也没有开口说要停。",
        "summary": "雨天的四天。窗帘拉着，手机里攒了姐姐的十一个未接来电。第四天傍晚，许野说了句“这样也挺好的，谁也不用装”。你给了自己的回答。",
    },
    {"key": "a3_04", "title": "3-04 关着的门", "cw": ["01"]},
    {"key": "a3_05", "title": "3-05 巡堤", "cw": ["01"]},
    {"key": "a3_06", "title": "3-06 水退了", "cw": ["01"]},
    {
        "key": "a3_07", "title": "3-07 空白的表", "cw": ["01", "04"],
        "desc": "关系里的催促、条件式的关心与不理解：姐姐把那张表从冰箱上取下来放在饭桌上，问你上面哪几个勾是真的。",
        "summary": "周六中午在姐姐家，姐姐把那张表从冰箱上取下来，问你“这上面哪几个勾是真的”。你给了她一个回答。",
    },
    {
        "key": "a3_08", "title": "3-08 坐在堤上的人", "cw": ["01", "02"],
        "desc": "“撑不下去”的念头（不含任何方法或过程描写）。按你的设置，这段默认跳过并显示一句摘要。",
        "summary": "那一晚你在堤上坐了很久。后来有人来了。",
    },
    {"key": "a3_09", "title": "3-09 最低的一格", "cw": ["01"]},
    {"key": "a4_01", "title": "4-01 木牌", "cw": ["01"]},
    {"key": "a4_02", "title": "4-02 十点前", "cw": ["01"]},
    {
        "key": "a4_03", "title": "4-03 一床被单", "cw": ["01", "04"],
        "desc": "关系里的催促、条件式的关心与一次站在门口的谈话：姐姐送来晒过的被单，没有像从前那样直接进门。",
        "summary": "周六上午，姐姐送来一床晒过的被单，站在门口没有进来。你给了她一个回答。",
    },
    {"key": "a4_04", "title": "4-04 工作台", "cw": ["01"]},
    {"key": "a4_05", "title": "4-05 接住 / 没有发生", "cw": ["01"]},
    {"key": "a4_06", "title": "4-06 泥线", "cw": ["01"]},
    {"key": "a4_07", "title": "4-07 后来的事", "cw": ["01"]},
    {"key": "a4_08", "title": "4-08 水位", "cw": ["01"]},
]


# ---------------------------------------------------------------------------
# 章节卡（只标明幕次，不剧透）
# ---------------------------------------------------------------------------
screen lw_chapter_card(title, subtitle):

    modal True
    zorder 185

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 900
        spacing 26

        text title size 44 font LW_FONT_SERIF color LW_INK xalign 0.5
        text subtitle size 24 color LW_INK_SOFT xalign 0.5
        null height 12
        textbutton "继续" action Return(True) style "lw_button" xalign 0.5


# ---------------------------------------------------------------------------
# 通用场景前提示卡（CW-03 / CW-04）
# ---------------------------------------------------------------------------
screen lw_reading_prompt(title, desc):

    modal True
    zorder 190

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 900
        spacing 20

        text "接下来这段：[title!t]" size 30 color LW_INK
        text desc size 24 color LW_INK

        text "你可以继续，也可以跳过这段、只看一句摘要。跳过不会影响故事走向，也不会被记录或评价。" size 22 color LW_INK_SOFT

        hbox:
            spacing 20
            textbutton "继续" action Return("play") style "lw_button"
            textbutton "跳过这段（看一句摘要）" action Return("skip_summary") style "lw_button"

        textbutton "在设置中修改" action Show("lw_settings") style "lw_small_button" text_size 20

        if persistent.lw_timeout_skip:
            timer 15.0 action Return("skip_summary")


# ---------------------------------------------------------------------------
# 结局卡（D-072）：只显示标题与一句台词；不出现 Good / Bad / True、分数、完成度、百分比
# ---------------------------------------------------------------------------
define LW_ENDING_CARDS = {
    "E-0": ("对的那句", "水尺上的泥线还在。她往下比了比——今天的水，比泥线低了一大截。"),
    "E-A1": ("在门口", "表从冰箱上拿下来了。冰箱空了半边，贴纸还留着。"),
    "E-A2": ("按时", "这个月的格子，全勾上了。"),
    "E-B1": ("并排", "十点差五分。她发过去一个字：在。他回：嗯。"),
    "E-B2": ("没开灯", "后来有人路过洪闸巷，七号楼一楼没有开灯。"),
    "E-C1": ("有位置", "她把包书皮的纸裁得笔直，像林师傅那样。"),
    "E-C2": ("隔壁", "布鞋是新的，走路不响。她没有回头。"),
}

# D-074：E-0《对的那句》按 4-07 的三条接住尾巴（e0_tail A/B/C）换结局卡台词；
# 不改标题、不显示路线字母，不出现评分 / 完成度。
define LW_ENDING_E0_TAIL_LINES = {
    "A": "冰箱上那块空着的地方还在。姐姐没有把表贴回去。",
    "B": "十点差五分，手机亮了一下。她发过去一个字：在。过一会儿，回来一个：嗯。",
    "C": "铺子最里头那张长工作台还在。她分扣子，林秀兰穿针，谁也没有催谁。",
}

init python:

    def lw_ending_card_data():
        eid = getattr(store, "inkv_ending_id", "") or ""
        title, line = LW_ENDING_CARDS.get(eid, ("后来的事", "日子还在往前过。"))
        if eid == "E-0":
            tail = getattr(store, "inkv_ending_tail", "") or ""
            if tail in LW_ENDING_E0_TAIL_LINES:
                line = LW_ENDING_E0_TAIL_LINES[tail]
        return title, line


screen lw_ending_card():

    modal True
    zorder 188

    $ _ec_title, _ec_line = lw_ending_card_data()

    ## 世界层：压暗当前场景（结局落在哪个场景，就留在哪个场景上），不铺满纯色。
    add Solid("#0A1013D9")

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 940
        spacing 22

        text "结局" size 22 color LW_WATER_ACCENT xalign 0.5
        text "《" + _ec_title + "》" size 54 font LW_FONT_SERIF color LW_WATER_TEXT xalign 0.5
        null height 8
        ## 记录层：主角自己的那一句，印在纸上（仍然只有一句，不评分、不显示路线）
        frame:
            style "lw_record_strip"
            xalign 0.5
            text _ec_line size 26 color LW_RECORD_INK xalign 0.5 text_align 0.5
        null height 14
        textbutton "继续" action Return(True) style "lw_button" xalign 0.5 xminimum 280 padding (36, 14, 36, 14)


# ---------------------------------------------------------------------------
# 读完之后
# 原「试读结束屏」；D-084 主菜单合并入口后改为「这一遍读完了」，并提示还有别的结局）
# ---------------------------------------------------------------------------
screen lw_reading_end():

    modal True
    zorder 195

    add Solid("#0A1013E6")

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 920
        spacing 22

        text "这一遍读完了" size 46 font LW_FONT_SERIF color LW_INK

        text "你读完了第一幕 1-01 ～ 1-08、第二幕 2-01 ～ 2-09、第三幕 3-01 ～ 3-09 与第四幕 4-01 ～ 4-08：33 个正式场景加示例场景 1-03，走到七个结局中的一个。" size 24 color LW_INK

        text "另外六个结局藏在别的选择里——可以读取存档，或者重新开始，换一条路再走一遍。" size 24 color LW_INK

        text "这段 demo 里没有任何数值、进度条、图标或提示音出现。" size 22 color LW_INK_SOFT

        hbox:
            spacing 20
            textbutton "重新开始" action Return("restart") style "lw_button"
            textbutton "返回标题" action Return("menu") style "lw_button"
            textbutton "求助资源" action Show("lw_resources") style "lw_button"


# ---------------------------------------------------------------------------
# 单场景播放（带 CW 门）
# ---------------------------------------------------------------------------
label lw_reading_play(key, title, cw, desc, summary):

    # 画面（D-056）：背景 / 初始立绘（2-02 / 2-06 用 BG-08a；3-07 立绘由 label_callback 按节点显示）
    $ lw_apply_scene_visual(key)

    # 音频草稿：按场景键同步 BGM / 雨天环境（D-055；可在设置关闭）
    $ lw_sync_scene_audio(key)

    # CW-02（模板 B）：默认跳过并显示摘要；只有设置允许播放时才出现“播放这段”。
    # 跳过 / 播放都调用同一个 ink 入口，由生成脚本里的 # cw-skip 段决定走原文、摘要还是直接汇合；
    # 两路径零变量差异，仅 cw_segment_begin("02") 在播放时置 flag_cwc02_played。
    if "02" in cw:
        call screen lw_scene_prompt_cw02
        $ _cw_decision = _return
        call expression "ink_" + key + "_entry" from _lw_reading_call_cw02
        return

    # CW-04：遵循设置里的三档模式
    if "04" in cw and persistent.lw_cw04_mode == "skip_no_summary":
        return
    if "04" in cw and persistent.lw_cw04_mode == "skip_summary":
        call screen lw_skipped_note(summary)
        return

    # 需要提示卡的场景：CW-03 / CW-04 / CW-07
    if ("04" in cw or "03" in cw or "07" in cw) and persistent.lw_prompt_cards:
        call screen lw_reading_prompt(title, desc)
        $ _cw_decision = _return
    else:
        $ _cw_decision = "play"

    if _cw_decision == "play":
        call expression "ink_" + key + "_entry" from _lw_reading_call_ink
    else:
        call screen lw_skipped_note(summary)

    return


# ---------------------------------------------------------------------------
# 试读主流程
# ---------------------------------------------------------------------------
label lw_reading_start:

    $ lw_apply_accessibility()
    $ lw_note_reset()
    scene bg paper

    # L1 开场总警告（与原型入口共用）
    call screen lw_cw_intro
    if _return == "leave":
        return

    # D-110：前引 0-00《四样东西》+ 人物介绍过场（参考《纸房子》：先用“物件 + 场所”建立预期，再进第一幕）
    #   · 设置 lw_show_cast_intro 关闭时，两段都跳过，直接进章节卡；
    #   · 前引标题卡上的「跳过前引与人物介绍」也只跳过本次，不改设置、不改任何状态；
    #   · 0-00 为零变量场景：跳过与播放不产生任何状态差异（只少读一段文本）。
    if persistent.lw_show_cast_intro:
        call screen lw_prologue_title
        if _return != "skip":
            call lw_reading_play("p_00", "前引 0-00 四样东西", ["01"], "", "")
            call screen lw_cast_intro

    call screen lw_chapter_card("第一幕　低水位日常", "1-01 ～ 1-08")

    call lw_reading_play("a1_01", "1-01 水位标尺", ["01"], "", "")
    call lw_reading_play("a1_02", "1-02 索书号", ["01"], "", "")
    call lw_play_scene_103
    call lw_reading_play("a1_04", "1-04 巷口", ["01"], "", "")
    call lw_reading_play("a1_05", "1-05 下周三", ["01"], "", "")
    call lw_reading_play("a1_06", "1-06 周日的饭", ["01", "04"], "关系里的催促、否定与条件式的关心：姐姐一家围在饭桌旁，说起作息表、复诊，和“你只要按表来”。", "周日的饭桌上，姐姐说起那张作息表和复诊的事。你给出了自己的回答。")
    call lw_reading_play("a1_07", "1-07 退水的滩涂", ["01"], "", "")
    call lw_reading_play("a1_08", "1-08 第一格", ["01"], "", "")

    call screen lw_chapter_card("第二幕　关系产生代价", "2-01 ～ 2-09")

    call lw_reading_play("a2_01", "2-01 表", ["01", "04"], "关系里的催促与条件式的关心：姐姐在微信里追问那张表今天完成了没有。", "周三晚上，姐姐发消息问表上的勾。你回了消息。")
    call lw_reading_play("a2_02", "2-02 改裤脚", ["01", "03"], "用药与就医（只作背景提及：明天上午的复诊，不含药名与诊室细节），以及裁缝铺里的一次邀请。", "秀兰裁缝铺里，林秀兰给了你十五块钱工钱，问你明天上午来不来。")
    call lw_reading_play("a2_03", "2-03 梅雨", ["01", "04"], "梅雨天里，姐姐一天打来三通电话：问伞、问表、问“今天怎么样”。", "梅雨下了三天。姐姐打了三通电话，你告诉她表上的勾打了。")
    call lw_reading_play("a2_04", "2-04 外号", ["01"], "", "")
    call lw_reading_play("a2_05", "2-05 家宴", ["01", "04"], "家宴上，姐姐当着全家人说“小禾最近好多了，每天都按表来”。", "周日家宴，姐姐当众说“小禾最近好多了”。饭桌上，所有人都在看你。")
    call lw_reading_play("a2_06", "2-06 灰线", ["01"], "", "")
    call lw_reading_play("a2_07", "2-07 两点十七分", ["01", "07"], "关系依赖与共同消耗：两个人一起把白天过成了夜里——不是谁拉谁，是谁也没有开口说要停。", "凌晨两点十七分，你下楼坐到许野门口的小板凳上。他一边修车，一边随口说了句“你最近白天就不怎么出门了哈”。你听进去了。")
    call lw_reading_play("a2_08", "2-08 提前的勾", ["01", "04"], "关系里的催促、条件式的关心与不理解：姐姐没打招呼来换被单，在床边看见了床头墙上的那张表。", "周六上午，姐姐提着排骨和被单来了，看见了床头墙上的那张表。你给了她一个回答。")
    call lw_reading_play("a2_09", "2-09 蝉", ["01"], "", "")

    call screen lw_chapter_card("第三幕　维持策略失效", "3-01 ～ 3-09")

    call lw_reading_play("a3_01", "3-01 涨水", ["01"], "", "")
    call lw_reading_play("a3_02", "3-02 占线", ["01", "04"], "关系里的催促与条件式的关心：涨水的第四天，姐姐从早到晚打来四通电话，问水、问饭、问“你今天到底怎么样”。", "涨水的第四天，姐姐打来四通电话。你回了几句话，自己都记不清是哪几句。")
    call lw_reading_play("a3_03", "3-03 四天", ["01", "07"], "关系依赖与共同消耗：雨连着下了四天，你们在一个屋里把白天和黑夜一起过没了——没有谁拉谁，只是谁也没有开口说要停。", "雨天的四天。窗帘拉着，手机里攒了姐姐的十一个未接来电。第四天傍晚，许野说了句“这样也挺好的，谁也不用装”。你给了自己的回答。")
    call lw_reading_play("a3_04", "3-04 关着的门", ["01"], "", "")
    call lw_reading_play("a3_05", "3-05 巡堤", ["01"], "", "")
    call lw_reading_play("a3_06", "3-06 水退了", ["01"], "", "")
    call lw_reading_play("a3_07", "3-07 空白的表", ["01", "04"], "关系里的催促、条件式的关心与不理解：姐姐把那张表从冰箱上取下来放在饭桌上，问你上面哪几个勾是真的。", "周六中午在姐姐家，姐姐把那张表从冰箱上取下来，问你“这上面哪几个勾是真的”。你给了她一个回答。")
    call lw_reading_play("a3_08", "3-08 坐在堤上的人", ["01", "02"], "“撑不下去”的念头（不含任何方法或过程描写）。按你的设置，这段默认跳过并显示一句摘要。", "那一晚你在堤上坐了很久。后来有人来了。")
    call lw_reading_play("a3_09", "3-09 最低的一格", ["01"], "", "")

    call screen lw_chapter_card("第四幕　学会在低水位里站立", "4-01 ～ 4-08")

    call lw_reading_play("a4_01", "4-01 木牌", ["01"], "", "")
    call lw_reading_play("a4_02", "4-02 十点前", ["01"], "", "")
    call lw_reading_play("a4_03", "4-03 一床被单", ["01", "04"], "关系里的催促、条件式的关心与一次站在门口的谈话：姐姐送来晒过的被单，没有像从前那样直接进门。", "周六上午，姐姐送来一床晒过的被单，站在门口没有进来。你给了她一个回答。")
    call lw_reading_play("a4_04", "4-04 工作台", ["01"], "", "")
    call lw_reading_play("a4_05", "4-05 接住 / 没有发生", ["01"], "", "")
    call lw_reading_play("a4_06", "4-06 泥线", ["01"], "", "")
    call lw_reading_play("a4_07", "4-07 后来的事", ["01"], "", "")
    call screen lw_ending_card
    call lw_reading_play("a4_08", "4-08 水位", ["01"], "", "")

    $ lw_stop_all_audio()
    call screen lw_reading_end
    if _return == "restart":
        $ renpy.full_restart()
    return