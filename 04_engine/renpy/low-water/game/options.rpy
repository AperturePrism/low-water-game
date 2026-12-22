# 《低水位》Ren'Py 工程配置（Phase 7 原型）
# 由 SDK 模板 options.rpy 改写；只保留原型必需项。

## 基本信息 ####################################################################

define config.name = _("低水位")
define gui.show_name = True
define config.version = "0.1.0-prototype"

define gui.about = _p("""
《低水位》（low-water）互动叙事原型 v0.1.0。
一个关于“带着不会消失的东西继续生活”的故事。
本原型只包含示例场景 1-03《九点四十》与 CW-02 跳过机制的占位段落，不是完整作品。
""")

## 可执行文件 / 目录短名（ASCII）
define build.name = "low-water"

# D-092：macOS 包 Info.plist 的 CFBundleIdentifier（此前为 SDK 默认 com.domain.game）
define build.mac_info_plist["CFBundleIdentifier"] = "com.lowwater.game"


## 声音 ########################################################################

define config.has_sound = True
define config.has_music = True
define config.has_voice = False


## 转场（初值；运行时由 systems/accessibility.rpy 的 lw_apply_accessibility 按「减少动效」覆盖）##

define config.enter_transition = None
define config.exit_transition = None
define config.intra_transition = None
define config.after_load_transition = None
define config.end_game_transition = None


## 窗口 ########################################################################

define config.window = "auto"
define config.window_show_transition = None
define config.window_hide_transition = None


## 偏好默认值 ##################################################################

default preferences.text_cps = 40
default preferences.afm_time = 15
default preferences.skip_unseen = False


## 存档目录 ####################################################################

define config.save_directory = "low-water"


## 图标 ########################################################################

define config.window_icon = "gui/window_icon.png"


## 构建配置 ####################################################################

init python:

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('game/systems/__pycache__/**', None)
    build.classify('game/testcases.rpy', None)
    build.classify('game/testcases.rpyc', None)
    build.classify('game/tests/**', None)
    build.classify('tests/**', None)
    build.classify('tests/*', None)
    build.classify('game/**/*.psd', None)
    build.classify('game/**/*.md', None)

    build.documentation('*.html')
    build.documentation('*.txt')

    # D-083：Android 自适应图标（RAPT 的 IconMaker 从 android.dist 根目录读取）
    build.classify('android-icon_foreground.png', 'android-icon_foreground.png')
    build.classify('android-icon_background.png', 'android-icon_background.png')