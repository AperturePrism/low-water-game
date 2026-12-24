# D-110 前引与人物介绍（参考《纸房子》的“前引 + 人物介绍过场”做法）
# 设计边界：
#   · 前引文本只在 01_narrative/ink/prologue/0-00-prologue.ink（唯一叙事来源），本文件只放 UI 与人物卡文案。
#   · 人物卡不写诊断、不写病例、不写“该怎么对待她”；只写「她怎么对你」与「一件东西」。
#   · 不出现 A/B/C 线字母、不出现好感度、不出现解锁进度；五张卡一开始就全部可看。
#   · 动效尊重 persistent.lw_reduce_motion：减少动效时直接静帧，不做淡入与生长。
#   · 可整体跳过（设置项 lw_show_cast_intro，默认开）；主菜单与快捷栏均可重看。

init offset = -1

# —— 人物卡数据（顺序 = 出场顺序：你自己 → 姐姐 → 对门 → 堤下街 → 图书馆）——
define LW_CAST = [
    {
        "tag": "你",
        "name": "沈禾",
        "role": "27 岁　市图书馆　合同制管理员",
        "object": "水尺本",
        "body": "三点四十会醒。醒了就坐着，等天亮，等闹钟。她记水位：一页一天，画一道横线，横线下面有时候写一句，有时候不写。",
        "quote": "「还好。」",
        "image": "images/cast/cast_04_shen_gauge.png",
        "voice": None,
    },
    {
        "tag": "姐姐",
        "name": "沈青",
        "role": "34 岁　小学语文教师",
        "object": "折了四折的 A4 表",
        "body": "她把担心做成表格：几点起，几点睡，一天走二十分钟。她真的相信，照着做，你就会好起来。她不是不爱你——她只是只有这一种办法。",
        "quote": "「按这个来。别自己乱改。」",
        "image": "images/cast/cast_01_sister_table.png",
        "voice": "audio/voice/v_shen_cast_table.mp3",
    },
    {
        "tag": "对门",
        "name": "许野",
        "role": "28 岁　修车，接零活",
        "object": "补好的内胎",
        "body": "一楼，门口常年一地零件。他不问你昨晚几点睡，也不劝你早点睡。你坐在他门口的小板凳上，他就把收音机拧小一点——两个人可以一整晚不说话。",
        "quote": "「补好了。」",
        "image": "images/cast/cast_02_xuye_tube.png",
        "voice": "audio/voice/v_xu_cast_tube.mp3",
    },
    {
        "tag": "堤下街",
        "name": "林秀兰",
        "role": "54 岁　秀兰裁缝铺",
        "object": "一铁盒扣子",
        "body": "铺子开了二十六年。她自己的手也抖，抖的时候就停下来，等它不抖了再穿针。她从不劝你想开点，只把要做的活儿说清楚。",
        "quote": "「掉了自己钉。别拿别针别着，扎人。」",
        "image": "images/cast/cast_03_lin_buttons.png",
        "voice": "audio/voice/v_lin_cast_buttons.mp3",
    },
    {
        "tag": "图书馆",
        "name": "老吴",
        "role": "58 岁　市图书馆　馆长",
        "object": "一叠借书登记卡",
        "body": "考核、检查、加班，他都替你挡在门外。他只要求一件事：书放对。做错了，他说「下回注意」，然后就没有下回了。",
        "quote": "「书放对了就行。」",
        "image": "images/cast/cast_05_wu_cards.png",
        "voice": "audio/voice/v_wu_cast_cards.mp3",
    },
]

# —— 动效（D-110）：减少动效开启时一律使用静帧 ——
transform lw_cast_fade_in:
    alpha 0.0
    yoffset 14
    ease 0.45 alpha 1.0 yoffset 0

transform lw_cast_rule_grow:
    xanchor 0.0
    xzoom 0.0
    ease 0.8 xzoom 1.0

transform lw_cast_still:
    alpha 1.0

# D-111：静物 1.5 秒极缓推近（在一个 420×525 的 viewport 内裁切，不越界）
transform lw_cast_push:
    xoffset 0
    yoffset 0
    ease 1.5 xoffset -9 yoffset -11

transform lw_cast_push_still:
    xoffset -9
    yoffset -11


init python:

    def lw_cast_fade():
        """人物卡 / 前引标题的入场动效；减少动效开启时返回静帧。"""
        if getattr(persistent, "lw_reduce_motion", False):
            return lw_cast_still
        return lw_cast_fade_in

    def lw_cast_rule():
        """水位线生长动效；减少动效开启时返回静帧。"""
        if getattr(persistent, "lw_reduce_motion", False):
            return lw_cast_still
        return lw_cast_rule_grow

    def lw_cast_count():
        return len(LW_CAST)

    def lw_cast_push_motion():
        """推近动效；减少动效开启时直接用末帧静帧。"""
        if getattr(persistent, "lw_reduce_motion", False):
            return lw_cast_push_still
        return lw_cast_push

    def lw_cast_voice_for(i):
        """翻到第 i 张卡时播放这一句（SET-22 关闭时不播）。"""
        try:
            idx = int(i) % len(LW_CAST)
            lw_play_voice(LW_CAST[idx].get("voice"))
        except Exception:
            pass

    def lw_cast_stop_voice():
        try:
            renpy.music.stop(channel="voice_ai", fadeout=0.3)
        except Exception:
            pass


# ---------------------------------------------------------------------------
# 前引标题卡（进入 0-00 之前；只标前引，不剧透）
# ---------------------------------------------------------------------------
screen lw_prologue_title():

    modal True
    zorder 186

    add Solid(LW_WATER_DEEP)
    add "images/bg/bg_01_dike_dusk.png" zoom 0.6667 alpha 0.20
    add Solid("#0A1013C0")

    vbox:
        xalign 0.5
        yalign 0.40
        spacing 20
        at lw_cast_fade()

        text "前　引" size 21 color LW_WATER_SOFT xalign 0.5
        text "四样东西" size 62 font LW_FONT_SERIF color LW_WATER_TEXT xalign 0.5
        add Solid(LW_WATER_ACCENT) xsize 96 ysize 2 xalign 0.5
        text "五月中旬。安澜堤的水比往年低。三点四十，你醒了。" size 23 color "#C9D0CC" xalign 0.5

    hbox:
        xalign 0.5
        ypos 588
        spacing 22

        textbutton "进入" action Return("play") style "lw_button"
        textbutton "跳过前引与人物介绍" action Return("skip") style "lw_small_button" text_size 20


# ---------------------------------------------------------------------------
# 人物介绍过场（五张卡，可前后翻、可跳过；from_menu=True 时用于主菜单/快捷栏重看）
# ---------------------------------------------------------------------------
screen lw_cast_intro(from_menu=False):

    modal True
    zorder 187

    default idx = 0

    $ _c = LW_CAST[idx]
    $ _n = len(LW_CAST)

    on "show" action Function(lw_cast_voice_for, 0)
    on "hide" action Function(lw_cast_stop_voice)

    add Solid(LW_WATER_DEEP)

    # 右：物件静物（AI 临时素材，见 asset-manifest）
    # 420×525 视口内放 440×550 的图，1.5 秒极缓推近后停住（减少动效时直接末帧）
    viewport:
        xpos 806
        ypos 64
        xysize (420, 525)
        mousewheel False
        draggable False
        scrollbars None
        child_size (440, 550)

        add _c["image"]:
            xysize (440, 550)
            at lw_cast_push_motion()

    add Solid(LW_WATER_RULE) xpos 806 ypos 64 xsize 420 ysize 1
    add Solid(LW_WATER_RULE) xpos 806 ypos 589 xsize 420 ysize 1

    # 左：文字
    vbox:
        xpos 92
        ypos 78
        xsize 660
        spacing 14
        at lw_cast_fade()

        text _c["tag"] size 20 color LW_WATER_ACCENT
        text _c["name"] size 74 font LW_FONT_SERIF color LW_WATER_TEXT

        add Solid(LW_WATER_ACCENT) xsize 300 ysize 2 at lw_cast_rule()

        text _c["role"] size 22 color LW_WATER_SOFT

        null height 6
        text "一件东西　" + _c["object"] size 21 color LW_WATER_ACCENT

        text _c["body"] size 23 color "#C9D0CC" line_spacing 8

        null height 4
        text _c["quote"] size 27 font LW_FONT_SERIF color LW_WATER_TEXT

    # 底：翻页与退出
    hbox:
        xpos 92
        ypos 626
        spacing 16

        textbutton "上一个" action [SetScreenVariable("idx", (idx - 1) % _n), Function(lw_cast_voice_for, (idx - 1) % _n)] style "lw_button" sensitive (idx > 0)
        if idx < _n - 1:
            textbutton "下一个" action [SetScreenVariable("idx", idx + 1), Function(lw_cast_voice_for, idx + 1)] style "lw_button"
        else:
            textbutton "开始" action (Hide("lw_cast_intro") if from_menu else Return("done")) style "lw_button"

        if from_menu:
            textbutton "关闭" action Hide("lw_cast_intro") style "lw_button"
        else:
            textbutton "跳过人物介绍" action Return("skip") style "lw_button"

    text (str(idx + 1) + " / " + str(_n)) size 20 color LW_WATER_DIM xpos 1104 ypos 640

    # 底：五道水位刻度（位置指示；当前这一道是那一格）
    hbox:
        xpos 806
        ypos 604
        spacing 9

        for _i in range(_n):
            add Solid(LW_WATER_ACCENT if _i == idx else LW_WATER_RULE):
                xsize (24 if _i == idx else 12)
                ysize (3 if _i == idx else 1)