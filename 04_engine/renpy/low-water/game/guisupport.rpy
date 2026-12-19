init -100 python in gui:

    def scale(n):
        return int(n)

init 100 python in gui:

    from store import config

    import sys
    import os
    # gui7 只存在于 Ren'Py SDK 的 launcher/game 中；发行包不带 launcher，
    # 直接跳过模板重生成，使用已随包分发的 game/gui 资源。
    _gui7_dir = os.path.join(config.renpy_base, "launcher", "game", "gui7")

    if not renpy.mobile and os.path.isdir(_gui7_dir):
        sys.path.insert(0, os.path.join(config.renpy_base, "launcher", "game"))

        from gui7.parameters import GuiParameters
        from gui7.images import ImageGenerator
        from gui7 import generate_gui

        p = GuiParameters(
            config.gamedir, config.gamedir,
            config.screen_width, config.screen_height,
            accent_color, "#000000", False, None,
            True, False, False, "gui")

        p.skip_backup = True

        generate_gui(p)

        _skip_backup = True
        _gui_images()
