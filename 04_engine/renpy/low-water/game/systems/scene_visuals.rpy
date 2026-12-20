# 《低水位》场景画面（D-056 Phase B AI 生成临时美术 + D-066 全素材接入 + D-068 4-03 沈青立绘扩用 + D-069 素材扩充包与 4-04 + D-071 4-05 + D-072 4-06～4-08）
#
# 资产（均为 AI 生成 · demo 临时资产 · 后续打磨逐步替换，D-060）：
#   images/bg/bg_01_dike_morning.png      BG-01a 安澜堤·晨 · 1920×1080（+ video/bg01_dike_morning_loop.webm 微动循环）
#   images/bg/bg_01_dike_dusk.png         BG-01b 安澜堤·暮 · 1920×1080（+ video/bg01_dike_dusk_loop.webm）
#   images/bg/bg_04_room_night.png        BG-04  洪闸巷 5 号楼出租屋·夜 · 1920×1080
#   images/bg/bg_05_alley_night.png       BG-05b 洪闸巷·夜 · 1920×1080（+ video/bg05_alley_night_loop.webm）
#   images/bg/bg_07_street_rain.png       BG-07b 堤下街·雨 · 1920×1080（+ video/bg07_street_rain_loop.webm）
#   images/bg/bg_08_tailor_open.png       BG-08a 秀兰裁缝铺·内（开门）· 1920×1080（Phase B）
#   images/bg/bg_08_tailor_closed.png     BG-08b 秀兰裁缝铺·关门（“今日休息”木牌）· 1920×1080（+ 微动循环）
#   images/bg/bg_08_tailor_workbench.png  BG-08c 秀兰裁缝铺·工作台 · 1920×1080（+ video/bg08_workbench_loop.webm）
#   images/bg/bg_09_sister_home.png       BG-09  姐姐家客厅兼餐厅 · 1920×1080
#   images/chars/shenqing_warm/worried.png  沈青立绘 900×1350 透明底（Phase B 画师稿/清洁版）
#   images/chars/ch_linxiulan_calm.png   林秀兰立绘 900×1350 透明底（AI 生成 · demo 临时资产）
#   images/chars/ch_xuye_calm.png        许野立绘 900×1350 透明底（AI 生成 · demo 临时资产）
#   images/bg/bg_10_bus_stop_rain.png     BG-10 堤下街口公交站·傍晚小雨（4-05 A/A-X）· 1920×1080
#   video/bg10_bus_stop_rain_loop.webm    BG-10 静帧经 ffmpeg zoompan 生成的 5.0 s / 1280×720 / 24fps / VP9 静音微动循环
#   images/bg/bg_11_dike_autumn.png       BG-11 安澜堤·秋日水尺与桂花（4-06 / 4-07 E-0 后 / 4-08）· 1920×1080
#   video/bg11_dike_autumn_loop.webm      BG-11 静帧经 ffmpeg zoompan 生成的 5.0 s / 1280×720 / 24fps / VP9 静音微动循环
#   video/bg01_gauge_morning_loop.webm   水位标尺·涨水晨（NA-81，5.06 s / 1280×720 / VP9 静音循环）
#   video/*_loop.webm（新增 6 段）         AI 静帧 + ffmpeg 程序化微动循环，5.0 s / 1280×720 / 24fps / VP9 静音
#
# 说明（D-069：能接入的素材全接入；未凭空新增叙事）：
#   · 背景：1-01/1-07/3-06 用安澜堤·晨；1-06/2-05/3-07 用姐姐家；2-01 用出租屋夜；2-03 用堤下街雨；
#     2-07/4-02 用洪闸巷夜；3-04 用裁缝铺关门；4-04 用裁缝铺工作台；1-05/2-02/2-06 沿用 BG-08a。
#     3-09 起始仍纸面，dike 起换堤上·暮（五点多收摊后的堤面）。其余单人/纸面场景保持纸面底。
#   · 立绘：沈青沿用 1-06/2-05/2-08/2-09/3-07/4-03；林秀兰 1-05/2-02/2-06/3-04（开门支）/4-01（进店后）/4-04（全程在场节点）；
#     许野 4-02（b_stall 起 / n_walk 与 n_door）。所有立绘仅在对应剧情节点显示，离场即隐藏。
#   · 微动循环视频：每段由对应静帧经正弦缓慢推拉生成，首尾 5.0s 可循环，无音轨；遵守视觉方向“低饱和、自然光、可触摸日常”，
#     无惊悚、无故障扭曲。可在设置里用“减少动效”之外的方式替换为静帧（后续打磨）。
# 未来替换 AI 资产时，只需替换 images/ 或 video/ 下同名文件并更新 asset-manifest。

image bg_dike_morning = Movie(play="video/bg01_dike_morning_loop.webm", loop=True)
image bg_dike_dusk = Movie(play="video/bg01_dike_dusk_loop.webm", loop=True)
image bg_room_night = "images/bg/bg_04_room_night.png"
image bg_alley_night = Movie(play="video/bg05_alley_night_loop.webm", loop=True)
image bg_street_rain = Movie(play="video/bg07_street_rain_loop.webm", loop=True)
image bg_tailor_closed = Movie(play="video/bg08_tailor_closed_loop.webm", loop=True)
image bg_tailor_workbench = Movie(play="video/bg08_workbench_loop.webm", loop=True)
image bg_sister_home = "images/bg/bg_09_sister_home.png"
image bg_tailor_open = "images/bg/bg_08_tailor_open.png"
image bg_gauge_morning = Movie(play="video/bg01_gauge_morning_loop.webm", loop=True)
image bg_bus_stop_rain = Movie(play="video/bg10_bus_stop_rain_loop.webm", loop=True)
image bg_dike_autumn = Movie(play="video/bg11_dike_autumn_loop.webm", loop=True)
image shenqing warm = "images/chars/shenqing_warm.png"
image shenqing worried = "images/chars/shenqing_worried.png"
image linxiulan calm = "images/chars/ch_linxiulan_calm.png"
image xuye calm = "images/chars/ch_xuye_calm.png"

# 立绘位置：右侧，底部贴齐，缩放 0.52（900×1350 → 468×702；虚拟分辨率 1280×720）
transform lw_sprite_right:
    xalign 0.80
    yalign 1.0
    zoom 0.52

default lw_current_visual_scene = ""

# 每个场景进入时的初始背景（不在表内的场景为纸面底 `bg paper`）
define LW_VISUAL_BG = {
    "a1_01": "bg_dike_morning",
    "a1_05": "bg_tailor_open",
    "a1_06": "bg_sister_home",
    "a1_07": "bg_dike_morning",
    "a2_01": "bg_room_night",
    "a2_02": "bg_tailor_open",
    "a2_03": "bg_street_rain",
    "a2_05": "bg_sister_home",
    "a2_06": "bg_tailor_open",
    "a2_07": "bg_alley_night",
    "a3_04": "bg_tailor_closed",
    "a3_06": "bg_dike_morning",
    "a3_07": "bg_sister_home",
    "a4_02": "bg_alley_night",
    "a4_04": "bg_tailor_workbench",
    "a4_06": "bg_dike_autumn",
    "a4_08": "bg_dike_autumn",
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
        """随剧情节点切换背景 / 立绘（由 label_callback 调用；D-066 / D-068 / D-069 扩展）。"""
        k = store.lw_current_visual_scene

        if k == "a1_05":
            if label_name == "ink_a1_05_scene_start":
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_05_scene_end":
                renpy.hide("linxiulan")

        elif k == "a1_06":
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

        elif k == "a2_02":
            if label_name == "ink_a2_02_scene_start":
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_02_scene_end":
                renpy.hide("linxiulan")

        elif k == "a2_05":
            if label_name == "ink_a2_05_scene_start":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_b_no_unheard":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_tail":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_05_scene_end":
                renpy.hide("shenqing")

        elif k == "a2_06":
            if label_name == "ink_a2_06_scene_start":
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_06_scene_end":
                renpy.hide("linxiulan")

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
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_09_tail":
                renpy.hide("shenqing")
                renpy.hide("linxiulan")
                lw_swap_bg("bg paper")

        elif k == "a3_01":
            if label_name == "ink_a3_01_levee_morning":
                lw_swap_bg("bg_gauge_morning")
            elif label_name == "ink_a3_01_library_arrive":
                lw_swap_bg("bg paper")

        elif k == "a3_04":
            if label_name in ("ink_a3_04_c_knock_2", "ink_a3_04_c_knock_1"):
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name in ("ink_a3_04_c_knock_0", "ink_a3_04_c_leave", "ink_a3_04_scene_end"):
                renpy.hide("linxiulan")

        elif k == "a3_07":
            if label_name == "ink_a3_07_lunch":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_choice":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name in ("ink_a3_07_tail", "ink_a3_07_departure"):
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_scene_end":
                renpy.hide("shenqing")

        elif k == "a3_09":
            if label_name in ("ink_a3_09_dike", "ink_a3_09_tail"):
                lw_swap_bg("bg_dike_dusk")

        elif k == "a4_01":
            if label_name == "ink_a4_01_inside":
                lw_swap_bg("bg_tailor_open")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_01_scene_end":
                renpy.hide("linxiulan")

        elif k == "a4_02":
            if label_name in ("ink_a4_02_b_stall", "ink_a4_02_n_walk", "ink_a4_02_n_door"):
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_02_n_back", "ink_a4_02_scene_end"):
                renpy.hide("xuye")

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

        elif k == "a4_04":
            if label_name in ("ink_a4_04_arrive", "ink_a4_04_offer", "ink_a4_04_c_take",
                              "ink_a4_04_c_think", "ink_a4_04_c_decline", "ink_a4_04_n_arrive"):
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_04_tail", "ink_a4_04_n_back", "ink_a4_04_scene_end"):
                renpy.hide("linxiulan")

        elif k == "a4_05":
            # 4-05 入口是纸面公共开场；进入 A/B/C 分支后按地点切入对应背景与立绘（D-071）。
            if label_name == "ink_a4_05_a_start":
                lw_swap_bg("bg_bus_stop_rain")
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_ax_start":
                lw_swap_bg("bg_bus_stop_rain")
            elif label_name == "ink_a4_05_a_caught":
                lw_swap_bg("bg_bus_stop_rain")
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_a_tail":
                lw_swap_bg("bg_room_night")
                renpy.hide("shenqing")
            elif label_name == "ink_a4_05_ax_tail":
                lw_swap_bg("bg_bus_stop_rain")
            elif label_name in ("ink_a4_05_b_start", "ink_a4_05_bx_start"):
                lw_swap_bg("bg_alley_night")
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_bx_tail":
                renpy.hide("xuye")
            elif label_name == "ink_a4_05_c_start":
                lw_swap_bg("bg_tailor_workbench")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_cx_work":
                lw_swap_bg("bg_tailor_workbench")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_cx_pass":
                lw_swap_bg("bg_tailor_closed")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_05_cx_tail":
                renpy.hide("linxiulan")
            elif label_name == "ink_a4_05_scene_end":
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")
                lw_swap_bg("bg paper")

        elif k == "a4_06":
            # 4-06《泥线》：安澜堤秋日水尺微动背景；沈禾独自一人，无立绘（D-072）。
            if label_name == "ink_a4_06_scene_start":
                lw_swap_bg("bg_dike_autumn")
            elif label_name == "ink_a4_06_scene_end":
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")

        elif k == "a4_07":
            # 4-07《后来的事》：按结局切换地点与立绘（D-072）；结局差异只在文本，不显示评分。
            if label_name in ("ink_a4_07_e_a1", "ink_a4_07_e_a2"):
                lw_swap_bg("bg_room_night")
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")
            elif label_name in ("ink_a4_07_e_b1", "ink_a4_07_e0_b"):
                lw_swap_bg("bg_alley_night")
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_07_e_b2":
                lw_swap_bg("bg_room_night")
                renpy.hide("xuye")
            elif label_name in ("ink_a4_07_e_c1", "ink_a4_07_e0_c"):
                lw_swap_bg("bg_tailor_workbench")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_07_e_c2":
                lw_swap_bg("bg_tailor_closed")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_07_e0_a", "ink_a4_07_e0_common"):
                lw_swap_bg("bg_dike_autumn")
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")
            elif label_name == "ink_a4_07_scene_end":
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")

        elif k == "a4_08":
            # 4-08《水位》：片尾，回到安澜堤秋日水尺；无立绘（D-072）。
            if label_name == "ink_a4_08_scene_start":
                lw_swap_bg("bg_dike_autumn")
            elif label_name == "ink_a4_08_scene_end":
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")

    def lw_visual_label_callback(label, abnormal=False):
        try:
            lw_visual_on_label(label)
        except Exception:
            # 画面层绝不阻断叙事流程
            pass

init 999 python:
    if lw_visual_label_callback not in config.label_callbacks:
        config.label_callbacks.append(lw_visual_label_callback)