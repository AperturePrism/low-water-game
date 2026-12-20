# 《低水位》原型 UI 样式（纸面主题：旧墙白底 + 墨黑字；见 02_art/visual-direction.md 第 5 节）
# 本文件只放样式与颜色常量，不改 screens.rpy 的默认结构。

init offset = -1

# —— 记录层（纸）：主角自己的记录——「此刻」便签、结局卡上的那一句 ——
define LW_RECORD_PAPER = "#E9E4D9"
define LW_RECORD_CARD = "#F4EFE3"   # 「此刻」便签纸面（D-079 起统一用这个常量；t23 校验其对比度）
define LW_RECORD_INK = "#23211F"
define LW_RECORD_INK_SOFT = "#5A554C"
define LW_RECORD_ACCENT = "#4F6E72"

# —— 世界层（暗水面 · 设计预览分支 design/dark-water）：背景、对话框、选项、菜单、提示卡、结局卡 ——
define LW_WATER = "#0F171A"
define LW_WATER_DEEP = "#0A1013"
define LW_WATER_PANEL = "#131C20E6"
define LW_WATER_BAR = "#0B1215B8"
define LW_WATER_CHOICE = "#141E22D9"
define LW_WATER_CHOICE_HOVER = "#24353CF2"
define LW_WATER_RULE = "#3B4B50"
define LW_WATER_TEXT = "#E9E4D8"
define LW_WATER_SOFT = "#A3ADA9"
define LW_WATER_ACCENT = "#8FB3B8"
define LW_WATER_DIM = "#6E7A78"

# 兼容旧名：各屏仍按旧名引用，纸面底改为暗水面底
define LW_PAPER = "#0F171A"
define LW_MAIN_PAPER = "#0F171A"
define LW_MAIN_BAND = "#0A1013"
define LW_MAIN_RULE = "#3B4B50"
define LW_MAIN_SOFT = "#A3ADA9"
define LW_MAIN_HOVER = "#1B272C"
define LW_MAIN_SELECT = "#22323A"
define LW_CHOICE_BG = "#141E22D9"
define LW_CHOICE_HOVER = "#24353CF2"
define LW_PAPER_DARK = "#0A1013"
define LW_INK = "#E9E4D8"
define LW_INK_SOFT = "#A3ADA9"
define LW_ACCENT = "#8FB3B8"
define LW_FONT_SANS = "fonts/SourceHanSansCN-Regular.otf"
define LW_FONT_SERIF = "fonts/NotoSerifSC-Regular.otf"

init python:
    def lw_choice_on_paper():
        """当前背景是否为纸面底（bg paper / 无背景）——选项排布据此选择居中或靠左避让立绘。"""
        try:
            tags = renpy.get_showing_tags("master")
        except Exception:
            return True
        if "bg" in tags:
            return True
        return not any(t.startswith("bg_") for t in tags)

    def lw_color_contrast(fg, bg):
        """WCAG 相对亮度对比度（供无障碍/可读性回归断言用；颜色可传 '#RRGGBB' 或 Color）。"""
        def _lin(v):
            c = v / 255.0
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        a, b = Color(fg), Color(bg)
        la = 0.2126 * _lin(a[0]) + 0.7152 * _lin(a[1]) + 0.0722 * _lin(a[2])
        lb = 0.2126 * _lin(b[0]) + 0.7152 * _lin(b[1]) + 0.0722 * _lin(b[2])
        hi, lo = max(la, lb), min(la, lb)
        return (hi + 0.05) / (lo + 0.05)

style lw_button is default:
    background Solid("#FFFFFF14")
    hover_background Solid("#FFFFFF2E")
    selected_idle_background Solid("#8FB3B833")
    selected_hover_background Solid("#8FB3B84D")
    padding (26, 12, 26, 12)
    xalign 0.0

style lw_button_text is default:
    font LW_FONT_SANS
    size 24
    color LW_WATER_TEXT
    hover_color "#FFFFFF"
    selected_idle_color "#FFFFFF"
    selected_hover_color "#FFFFFF"
    insensitive_color LW_WATER_DIM
    xalign 0.5

style lw_small_button is default:
    background Solid("#FFFFFF14")
    hover_background Solid("#FFFFFF2E")
    selected_idle_background Solid("#8FB3B833")
    selected_hover_background Solid("#8FB3B84D")
    padding (16, 7, 16, 7)
    xalign 0.0

style lw_small_button_text is default:
    font LW_FONT_SANS
    size 22
    color LW_WATER_TEXT
    hover_color "#FFFFFF"
    selected_idle_color "#FFFFFF"
    selected_hover_color "#FFFFFF"
    insensitive_color LW_WATER_DIM
    xalign 0.5

# 「我现在需要离开」：暂停菜单 / 快捷菜单里的入口按钮（第一位）
style lw_leave_button is default:
    background Solid("#FFFFFF1F")
    hover_background Solid("#FFFFFF33")
    padding (22, 10, 22, 10)
    xalign 0.5

style lw_leave_button_text is default:
    font LW_FONT_SANS
    size 22
    color LW_WATER_TEXT
    hover_color "#FFFFFF"
    xalign 0.5

# 记录层纸条：结局卡上主角自己的那一句
style lw_record_strip is frame:
    background Solid(LW_RECORD_PAPER)
    padding (34, 18, 34, 18)

# 记录层（纸面）按钮：纸底墨字（D-079）
# 世界层的 lw_button / lw_small_button 是「半透明白底 + 纸色字」，放在纸色便签上几乎看不见；
# 「此刻」便签（background #F4EFE3）内部的按钮改用这一组，世界层按钮本体不受影响。
style lw_record_small_button is default:
    background Solid("#00000010")
    hover_background Solid("#00000024")
    selected_idle_background Solid("#4F6E7238")
    selected_hover_background Solid("#4F6E7252")
    padding (16, 7, 16, 7)
    xalign 0.0

style lw_record_small_button_text is default:
    font LW_FONT_SANS
    size 22
    color LW_RECORD_INK
    hover_color "#000000"
    selected_idle_color LW_RECORD_ACCENT
    selected_hover_color LW_RECORD_ACCENT
    insensitive_color "#8A8478"
    xalign 0.5

# 记录层主按钮：「写下」（墨色实底、纸色字）
style lw_record_primary_button is default:
    background Solid("#23211F")
    hover_background Solid("#4F6E72")
    padding (18, 7, 18, 7)
    xalign 0.0

style lw_record_primary_button_text is default:
    font LW_FONT_SANS
    size 22
    color LW_RECORD_PAPER
    hover_color "#FFFFFF"
    insensitive_color "#BEB8AC"
    xalign 0.5

style lw_record_button is lw_record_small_button:
    padding (26, 12, 26, 12)
    xalign 1.0

style lw_record_button_text is lw_record_small_button_text:
    size 24
