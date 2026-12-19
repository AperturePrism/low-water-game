# 《低水位》原型 UI 样式（纸面主题：旧墙白底 + 墨黑字；见 02_art/visual-direction.md 第 5 节）
# 本文件只放样式与颜色常量，不改 screens.rpy 的默认结构。

init offset = -1

define LW_PAPER = "#E9E4D9"
# 纸面主题公共常量（D-070 UI/UX 优化；供 screens.rpy 与各界面引用）
define LW_MAIN_PAPER = "#E9E4D9"
define LW_MAIN_BAND = "#DDD5C6"
define LW_MAIN_RULE = "#B9AE9A"
define LW_MAIN_SOFT = "#6E685C"
define LW_MAIN_HOVER = "#CFC4AE"
define LW_MAIN_SELECT = "#C4BBA8"
define LW_CHOICE_BG = "#F4EFE3DC"
define LW_CHOICE_HOVER = "#DCCBA4F5"

define LW_PAPER_DARK = "#D9D2C3"
define LW_INK = "#23211F"
define LW_INK_SOFT = "#5A554C"
define LW_ACCENT = "#4F6E72"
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

style lw_button is default:
    background Solid("#D9D2C3")
    hover_background Solid("#C4B89E")
    selected_idle_background Solid("#A9BCC0")
    selected_hover_background Solid("#9DB0B3")
    padding (26, 12, 26, 12)
    xalign 0.0

style lw_button_text is default:
    font LW_FONT_SANS
    size 24
    color "#23211F"
    hover_color "#23211F"
    selected_idle_color "#1C2B2C"
    selected_hover_color "#1C2B2C"
    insensitive_color "#8E897E"
    xalign 0.5

style lw_small_button is default:
    background Solid("#DDD5C4")
    hover_background Solid("#C4B89E")
    selected_idle_background Solid("#A9BCC0")
    selected_hover_background Solid("#9DB0B3")
    padding (16, 7, 16, 7)
    xalign 0.0

style lw_small_button_text is default:
    font LW_FONT_SANS
    size 22
    color "#23211F"
    hover_color "#23211F"
    selected_idle_color "#1C2B2C"
    selected_hover_color "#1C2B2C"
    insensitive_color "#8E897E"
    xalign 0.5

# 「我现在需要离开」：暂停菜单 / 快捷菜单里的入口按钮（第一位）
style lw_leave_button is default:
    background Solid("#C9BFAA")
    hover_background Solid("#B5A88E")
    padding (22, 10, 22, 10)
    xalign 0.5

style lw_leave_button_text is default:
    font LW_FONT_SANS
    size 22
    color "#23211F"
    hover_color "#23211F"
    xalign 0.5