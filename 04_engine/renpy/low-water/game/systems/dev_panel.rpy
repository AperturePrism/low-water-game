# 《低水位》F9 调试面板（仅开发版；release 构建中 config.developer 为 False → 完全不显示）
# 用途：验证隐性变量在引擎中真实存在且更新正确；玩家视角永远看不到任何数值（PB-04）。

screen lw_dev_overlay():
    zorder 250
    if config.developer:
        key "K_F9" action ToggleField(persistent, "lw_dev_panel")


screen lw_dev_panel():
    zorder 260
    if config.developer and persistent.lw_dev_panel:
        frame:
            xalign 1.0
            yalign 0.0
            background Solid("#23211FE6")
            padding (14, 10, 14, 10)

            vbox:
                spacing 2
                text "DEV · F9 开关（仅开发版）" size 16 color "#E3B36B"
                text "maintenance = [inkv_maintenance]" size 18 color "#E9E4D9"
                text "exposure_sister = [inkv_exposure_sister]" size 18 color "#E9E4D9"
                text "accuracy_sister = [inkv_accuracy_sister]" size 18 color "#E9E4D9"
                text "_cw_decision = [_cw_decision]" size 18 color "#E9E4D9"
                text "flag_cwc02_played = [flag_cwc02_played]" size 18 color "#E9E4D9"
                text "cw02_demo_seen = [inkv_cw02_demo_seen]" size 18 color "#E9E4D9"


init python:
    config.overlay_screens.append("lw_dev_overlay")
    config.overlay_screens.append("lw_dev_panel")