# 《低水位》场景画面（D-056：Phase B AI 辅助稿作为首版临时美术接入）
#
# 资产：
#   images/bg/bg_08_tailor_open.png     BG-08a 秀兰裁缝铺·内（开门）· 1920×1080
#   images/chars/shenqing_warm.png      沈青 · 温和笑 · 900×1350 透明底
#   images/chars/shenqing_worried.png   沈青 · 着急 / 压低声音 · 900×1350 透明底
# 来源：02_art/phase-b-deliverables/（AI 辅助稿，非人工重绘终稿；用户 2026-12-19 决定先采用为首版临时美术）
# 说明：仅接入 2-02 / 2-06 的 BG-08a 与 3-07 的沈青立绘；其余场景仍为纸面底。
#       未来人工重绘替换时，只需替换 images/ 下同名文件并更新 asset-manifest。

image bg_tailor_open = "images/bg/bg_08_tailor_open.png"
image shenqing warm = "images/chars/shenqing_warm.png"
image shenqing worried = "images/chars/shenqing_worried.png"

# 立绘位置：右侧，底部贴齐，缩放 0.52（900×1350 → 468×702；虚拟分辨率 1280×720）
transform lw_sprite_right:
    xalign 0.80
    yalign 1.0
    zoom 0.52

default lw_current_visual_scene = ""

# 每个场景进入时的画面（背景 / 初始立绘）
define LW_VISUAL_BG = {
    "a2_02": "bg_tailor_open",
    "a2_06": "bg_tailor_open",
}

init python:

    def lw_apply_scene_visual(key):
        """按试读场景键设置背景并清空立绘；非 BG-08a 场景回到纸面底。"""
        k = key or ""
        store.lw_current_visual_scene = k
        renpy.scene()
        if k in LW_VISUAL_BG:
            renpy.show(LW_VISUAL_BG[k])
        else:
            renpy.show("bg paper")

    def lw_visual_on_label(label_name, *args):
        """3-07 内的沈青立绘随剧情节点出现 / 换表情（由 label_callback 调用）。"""
        if store.lw_current_visual_scene != "a3_07":
            return
        if label_name == "ink_a3_07_lunch":
            renpy.show("shenqing warm", at_list=[lw_sprite_right])
        elif label_name == "ink_a3_07_choice":
            renpy.show("shenqing worried", at_list=[lw_sprite_right])
        elif label_name in ("ink_a3_07_tail", "ink_a3_07_departure"):
            renpy.show("shenqing warm", at_list=[lw_sprite_right])
        elif label_name == "ink_a3_07_scene_end":
            renpy.hide("shenqing")

    def lw_visual_label_callback(label, abnormal=False):
        try:
            lw_visual_on_label(label)
        except Exception:
            # 画面层绝不阻断叙事流程
            pass

init 999 python:
    if lw_visual_label_callback not in config.label_callbacks:
        config.label_callbacks.append(lw_visual_label_callback)