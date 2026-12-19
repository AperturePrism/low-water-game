# 《低水位》场景画面（D-056 Phase B AI 生成临时美术 + D-066 全素材接入 + D-068 4-03 沈青立绘扩用）
#
# 资产（均为 AI 生成 · demo 临时资产 · 后续打磨逐步替换，D-060）：
#   images/bg/bg_08_tailor_open.png       BG-08a 秀兰裁缝铺·内（开门）· 1920×1080（视觉方向 BG-08）
#   images/chars/shenqing_warm.png        沈青 · 温和笑 · 900×1350 透明底
#   images/chars/shenqing_worried.png     沈青 · 着急 / 压低声音 · 900×1350 透明底
#   video/bg01_gauge_morning_loop.webm     水位标尺·涨水晨（NA-81 视频草稿去音轨运行期副本，5.06 s / 1280×720 / WebM(VP9) 静音循环）
# 来源：02_art/phase-b-deliverables/（画师子 Agent，2026-12-19）与 02_art/video-drafts/（video_generation，2026-12-19）。
# 说明（D-066：能接入的素材全接入；未凭空新增素材）：
#   · BG-08a：1-05《下周三》整场（店内）、2-02《改裤脚》、2-06《灰线》、2-09 去裁缝铺分支（w_c → tail 回纸面）、
#     4-01《木牌》进店后（inside 起，门口之前仍为纸面）；3-04《关着的门》门是关着的，刻意不用“开门”背景。
#   · 沈青立绘：1-06《周日的饭》（schedule_appears 起 warm → a1_no worried → after_lunch warm）、2-05《家宴》（入场 warm →
#     b_no_unheard worried → tail warm）、2-08《提前的勾》（saw_table 起 worried）、2-09 去姐姐家分支（w_a warm → tail 收起）、
#     3-07《空白的表》（原有：lunch warm → choice worried → tail/departure warm）、
#     4-03《一床被单》（A 线：c_yes worried → c_yes_talk warm；c_deflect worried；c_closed 不开门不显示立绘；tail 隐藏；
#     非 A 线：n_door worried → n_back 隐藏）。
#   · 视频 NA-81：3-01《涨水》levee_morning 段落（红白警戒线、石阶涨水与水尺，与正文吻合；library_arrive 起回纸面）。
#   · 其余场景（含单人、纸面默念、夜堤 3-08 等）保持纸面底。
# 未来替换 AI 资产时，只需替换 images/ 或 video/ 下同名文件并更新 asset-manifest。

image bg_tailor_open = "images/bg/bg_08_tailor_open.png"
image bg_gauge_morning = Movie(play="video/bg01_gauge_morning_loop.webm", loop=True)
image shenqing warm = "images/chars/shenqing_warm.png"
image shenqing worried = "images/chars/shenqing_worried.png"

# 立绘位置：右侧，底部贴齐，缩放 0.52（900×1350 → 468×702；虚拟分辨率 1280×720）
transform lw_sprite_right:
    xalign 0.80
    yalign 1.0
    zoom 0.52

default lw_current_visual_scene = ""

# 每个场景进入时的初始背景（不在表内的场景为纸面底 `bg paper`）
define LW_VISUAL_BG = {
    "a1_05": "bg_tailor_open",
    "a2_02": "bg_tailor_open",
    "a2_06": "bg_tailor_open",
}

init python:

    def lw_swap_bg(image_name):
        """整屏换背景（清空当前展示层后显示指定背景）。"""
        renpy.scene()
        renpy.show(image_name)

    def lw_apply_scene_visual(key):
        """按试读场景键设置初始背景并清空立绘；不在 LW_VISUAL_BG 的场景回到纸面底。"""
        k = key or ""
        store.lw_current_visual_scene = k
        renpy.scene()
        if k in LW_VISUAL_BG:
            renpy.show(LW_VISUAL_BG[k])
        else:
            renpy.show("bg paper")

    def lw_visual_on_label(label_name, *args):
        """随剧情节点切换背景 / 沈青立绘（由 label_callback 调用；D-066 扩展）。"""
        k = store.lw_current_visual_scene

        if k == "a1_06":
            if label_name == "ink_a1_06_schedule_appears":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_06_a1_no":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_06_schedule_handed":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_06_after_lunch":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_06_scene_end":
                renpy.hide("shenqing")

        elif k == "a2_05":
            if label_name == "ink_a2_05_scene_start":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_b_no_unheard":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_tail":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_scene_end":
                renpy.hide("shenqing")

        elif k == "a2_08":
            if label_name == "ink_a2_08_saw_table":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_08_scene_end":
                renpy.hide("shenqing")

        elif k == "a2_09":
            if label_name == "ink_a2_09_w_a":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_09_w_c":
                lw_swap_bg("bg_tailor_open")
            elif label_name == "ink_a2_09_tail":
                renpy.hide("shenqing")
                lw_swap_bg("bg paper")

        elif k == "a3_01":
            if label_name == "ink_a3_01_levee_morning":
                lw_swap_bg("bg_gauge_morning")
            elif label_name == "ink_a3_01_library_arrive":
                lw_swap_bg("bg paper")

        elif k == "a3_07":
            if label_name == "ink_a3_07_lunch":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_choice":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name in ("ink_a3_07_tail", "ink_a3_07_departure"):
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_scene_end":
                renpy.hide("shenqing")

        elif k == "a4_01":
            if label_name == "ink_a4_01_inside":
                lw_swap_bg("bg_tailor_open")

        elif k == "a4_03":
            if label_name == "ink_a4_03_c_yes":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_03_c_yes_talk":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_03_c_deflect":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_03_n_door":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_03_tail", "ink_a4_03_n_back", "ink_a4_03_scene_end"):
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
