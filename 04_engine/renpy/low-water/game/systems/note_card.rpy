# 《低水位》「此刻手记」—— D-045 试点（先挂 3-04《关着的门》，2026-12-19 用户批准）
# 依据：00_docs/state-panel-proposal.md（方案 A）/ 00_docs/mechanism-spec.md §3 §6
# 原则：
#   · 非数值词条 + 玩家自述；不显示任何数值 / 条形 / 进度 / 红绿好坏色 / 图标 / 提示音。
#   · 词条只由 ink 场景在剧情节点显式写入（inkv_note_1 … inkv_note_5），不由三轴自动推导，也不能反推三轴。
#   · 玩家自述（inkv_note_self）不参与任何轴判定、不改门槛或结局，只由 ink 在极少量旁白里引用。
#   · 入口：对话框右上角折角便签「此刻」/ 键盘 H / 手柄 Y；每次词条变化自动翻开 1.6 秒（设置里可关）。
#   · 减少动效开启时：直接出现 / 消失，不做淡入位移。
# D-079（2026-12-20 v1.22 观感走查）：便签内按钮改用记录层纸底墨字样式（lw_record_*_button），
#   修复 D-075 暗水面重做后「还撑得住/说不清/不太行/写下/留空/合上」在纸色便签上几乎不可见；
#   右上角「此刻」入口改为深色底 + 浅水色字（只留打开的便签本身是纸色）。

init -4 python:
    import time as _lw_note_time

    LW_NOTE_SLOTS = 5
    LW_NOTE_MAX_LEN = 12
    LW_NOTE_FLASH_SECONDS = 1.6

    def lw_note_lines():
        """当前手记词条（按 note_1 … note_5 顺序；空字符串不显示）。"""
        out = []
        for _i in range(1, LW_NOTE_SLOTS + 1):
            _v = getattr(store, "inkv_note_%d" % _i, "")
            if _v:
                out.append(_v)
        return out

    def lw_note_sig():
        return tuple(lw_note_lines())

    def lw_note_reset():
        """试读开场：清空手记与自述（D-045 试点仅 3-04 写词条）。"""
        for _i in range(1, LW_NOTE_SLOTS + 1):
            setattr(store, "inkv_note_%d" % _i, "")
        store.inkv_note_self = ""
        store.lw_note_self_buf = ""
        store.lw_note_snapshot = ()
        store.lw_note_flash_show = False
        store.lw_note_flash_prev = []
        store.lw_note_flash_cur = []

    def lw_note_sync():
        """静默对齐快照（读档等），不触发自动翻开。"""
        store.lw_note_snapshot = lw_note_sig()
        store.lw_note_flash_show = False

    def lw_note_check():
        """每次交互前检查词条变化；有变化且开启“自动翻开”时，在右上角翻开 1.6 秒。"""
        _cur = lw_note_sig()
        _prev = store.lw_note_snapshot
        if _prev is None:
            store.lw_note_snapshot = _cur
            return
        if _cur == _prev:
            return
        store.lw_note_snapshot = _cur
        if getattr(persistent, "lw_note_auto", True) and _cur:
            store.lw_note_flash_prev = [x for x in _prev if x not in _cur]
            store.lw_note_flash_cur = list(_cur)
            store.lw_note_flash_show = True
            store.lw_note_flash_until = _lw_note_time.time() + LW_NOTE_FLASH_SECONDS

    def lw_note_flash_alive():
        return bool(store.lw_note_flash_show) and (_lw_note_time.time() < store.lw_note_flash_until)

    def lw_note_flash_remain():
        return max(0.05, store.lw_note_flash_until - _lw_note_time.time())

    def lw_note_set_self(v):
        """玩家自述：词卡 / 留空。不参与任何判定；只保存。"""
        store.inkv_note_self = v or ""
        store.lw_note_self_buf = ""

    def lw_note_commit_self():
        """玩家自述：自由写（≤12 字，仅排版限制；不审核、不纠正）。"""
        _t = (store.lw_note_self_buf or "").strip()
        store.inkv_note_self = _t[:LW_NOTE_MAX_LEN]
        store.lw_note_self_buf = ""

    def lw_note_scale(base):
        return int(round(base * persistent.lw_font_scale / 100.0))

    # H 键默认为“隐藏对话框”，这里让给「此刻」手记（试点）
    if "hide_windows" in config.keymap:
        config.keymap["hide_windows"] = [k for k in config.keymap["hide_windows"] if k != "noshift_K_h"]

init python:
    config.interact_callbacks.append(lw_note_check)
    config.after_load_callbacks.append(lw_note_sync)
    config.overlay_screens.append("lw_note_overlay")

default lw_note_snapshot = None
default lw_note_flash_show = False
default lw_note_flash_prev = []
default lw_note_flash_cur = []
default lw_note_flash_until = 0.0
default lw_note_self_buf = ""


# ---------------------------------------------------------------------------
# 样式
# ---------------------------------------------------------------------------
# D-079：「此刻」入口从纸色小牌改为深色底 + 纸色字（世界层按钮），只留打开的便签本身是纸色
style lw_note_tab is lw_small_button:
    background Solid("#0B1215CC")
    hover_background Solid("#24353CF2")
    padding (16, 8, 16, 8)
    xalign 1.0

style lw_note_tab_text is lw_small_button_text:
    font LW_FONT_SERIF
    color LW_WATER_ACCENT
    hover_color LW_WATER_TEXT
    size 19

style lw_note_flash_button is default:
    background Solid("#F4EFE3F5")
    hover_background Solid("#EFEAE0F5")
    padding (22, 16, 22, 16)
    xmaximum 420
    xalign 1.0

# D-079：输入框本体不再自带底（空内容时会缩成一条细缝），底框交给 lw_note_input_frame
style lw_note_input is input:
    font LW_FONT_SANS
    size 22
    color LW_RECORD_INK

style lw_note_input_frame is default:
    background Solid("#FFFFFFCC")
    padding (10, 6, 10, 6)
    yalign 0.5


transform lw_note_flash_in:
    alpha 0.0
    linear 0.25 alpha 1.0


# ---------------------------------------------------------------------------
# 常驻覆盖层：右上角「此刻」入口 + 词条变化时自动翻开 1.6 秒
# zorder 90：低于设置（210）、提示卡（190）、离开（300）等模态屏，被它们盖住
# ---------------------------------------------------------------------------
screen lw_note_overlay():

    zorder 90

    if quick_menu:
        $ _lv_ts = lw_note_scale(19)

        # 键盘 H / 手柄 Y 打开（与点「此刻」等价）
        key "K_h" action Show("lw_note_card")
        key "pad_y_press" action Show("lw_note_card")

        textbutton "此刻":
            style "lw_note_tab"
            text_size _lv_ts
            action Show("lw_note_card")
            xoffset -24
            yoffset 16

        if lw_note_flash_alive():
            timer lw_note_flash_remain() action SetVariable("lw_note_flash_show", False)
            use lw_note_flash_box


# 自动翻开的小卡片（只读；点一下打开完整便签）
screen lw_note_flash_box():

    $ _fs = lw_note_scale(20)
    $ _bs = lw_note_scale(19)

    if persistent.lw_reduce_motion:
        button:
            style "lw_note_flash_button"
            action [SetVariable("lw_note_flash_show", False), Show("lw_note_card")]
            xoffset -24
            yoffset 64

            vbox:
                spacing 4
                text "此刻" size _bs font LW_FONT_SERIF color LW_RECORD_ACCENT
                for _ln in lw_note_flash_prev:
                    text _ln size _fs color LW_RECORD_INK_SOFT strikethrough True
                for _ln in lw_note_flash_cur:
                    text _ln size _fs color LW_RECORD_INK
    else:
        button:
            style "lw_note_flash_button"
            at lw_note_flash_in
            action [SetVariable("lw_note_flash_show", False), Show("lw_note_card")]
            xoffset -24
            yoffset 64

            vbox:
                spacing 4
                text "此刻" size _bs font LW_FONT_SERIF color LW_RECORD_ACCENT
                for _ln in lw_note_flash_prev:
                    text _ln size _fs color LW_RECORD_INK_SOFT strikethrough True
                for _ln in lw_note_flash_cur:
                    text _ln size _fs color LW_RECORD_INK


# ---------------------------------------------------------------------------
# 完整便签：「此刻」词条（≤5 行）+ 底部「我现在……」自述（词卡 / 自由写 ≤12 字 / 留空）
# ---------------------------------------------------------------------------
screen lw_note_card():

    modal True
    zorder 240

    add Solid("#00000066")

    $ _hs = lw_note_scale(30)
    $ _ns = lw_note_scale(22)
    $ _ss = lw_note_scale(18)
    $ _lines = lw_note_lines()
    $ _vph = 330 if persistent.lw_font_scale <= 100 else (360 if persistent.lw_font_scale <= 125 else 350)
    $ _iw = 230 if persistent.lw_font_scale <= 100 else (290 if persistent.lw_font_scale <= 125 else 330)

    frame:
        xalign 0.5
        yalign 0.5
        xsize 680
        background Solid(LW_RECORD_CARD)
        padding (38, 26, 38, 22)

        vbox:
            spacing 8

            text "此刻" size _hs font LW_FONT_SERIF color LW_RECORD_ACCENT
            text "随手记的一张便签。不评分，也不记数。" size _ss color LW_RECORD_INK_SOFT

            # 词条 + 自述放在视口里：175% 字号下内容超出时可在便签内滚动，标题与「合上」始终可见
            viewport:
                xsize 604
                ysize _vph
                scrollbars "vertical"
                # 便签内滚动条改纸面配色（默认滚动条是给暗色界面的浅水色）
                vscrollbar_unscrollable "hide"
                vscrollbar_xsize 8
                vscrollbar_base_bar Solid("#00000012")
                vscrollbar_thumb Solid("#4F6E7273")
                mousewheel True
                draggable True

                vbox:
                    spacing 10
                    xsize 566

                    if _lines:
                        for _ln in _lines:
                            text _ln size _ns color LW_RECORD_INK
                    else:
                        text "（还没有写下什么。）" size _ns color LW_RECORD_INK_SOFT

                    null height 4

                    text "我现在……" size _ns color LW_RECORD_INK

                    hbox:
                        spacing 8
                        textbutton "还撑得住" action Function(lw_note_set_self, "还撑得住") style "lw_record_small_button" text_size _ss selected (inkv_note_self == "还撑得住")
                        textbutton "说不清" action Function(lw_note_set_self, "说不清") style "lw_record_small_button" text_size _ss selected (inkv_note_self == "说不清")
                        textbutton "不太行" action Function(lw_note_set_self, "不太行") style "lw_record_small_button" text_size _ss selected (inkv_note_self == "不太行")

                    hbox:
                        spacing 8
                        frame:
                            style "lw_note_input_frame"
                            xminimum _iw + 20
                            input value VariableInputValue("lw_note_self_buf") length LW_NOTE_MAX_LEN exclude "{}[]" style "lw_note_input" pixel_width _iw
                        textbutton "写下" action Function(lw_note_commit_self) style "lw_record_primary_button" text_size _ss yalign 0.5
                        textbutton "留空" action Function(lw_note_set_self, "") style "lw_record_small_button" text_size _ss yalign 0.5

                    if inkv_note_self:
                        text "已写：[inkv_note_self]" size _ss color LW_RECORD_INK_SOFT
                    else:
                        text "（可以留空。写下的只是你自己的话，不影响故事。）" size _ss color LW_RECORD_INK_SOFT

            textbutton "合上" action Hide("lw_note_card") style "lw_record_button" xalign 1.0

    key "K_h" action Hide("lw_note_card")
    key "game_menu" action Hide("lw_note_card")
