# 《低水位》内容警告与可退出机制（CW 系统）—— Phase 7 原型实现
# 依据：00_docs/content-warning-plan.md（v0.2）、00_docs/accessibility-spec.md、00_docs/prototype-brief.md
# 规则：警告平实、不剧透、不吓人；跳过零惩罚；跳过与播放走同一汇合点、变量零差异。

default _cw_decision = "play"
default flag_cwc02_played = False

# ---------------------------------------------------------------------------
# 通用：任务书里的固定元数据（仅描述，不含剧透）
# ---------------------------------------------------------------------------
define LW_CW_LIST = [
    ("CW-01", "心理健康主题", "主角与自己的精神状况长期共处：情绪低落、疲惫、失眠、注意力难以集中、对日常事务感到吃力。这是作品的基本质地。", "全篇", "可跳过：否", "默认：正常播放"),
    ("CW-02", "自伤 / 自杀意念", "角色提及“不想再撑下去”一类念头，不含任何方法与过程描写，以暗示与事后关怀呈现。", "第二幕末～第三幕", "可跳过：是", "默认：跳过并显示摘要"),
    ("CW-03", "用药与就医", "药盒、复诊、与医生的简短对话等背景性内容；不含药名、剂量、处方细节。", "第一～四幕，零散", "可跳过：是", "默认：正常播放"),
    ("CW-04", "关系中的不理解与言语压力", "家庭 / 亲密关系里的催促、否定、条件式关心、“你只要……就好”一类对话。", "第一～四幕，集中于第二幕", "可跳过：是", "默认：正常播放（可见提示卡）"),
    ("CW-05", "酒精 / 物质使用", "角色饮酒或提及饮酒的日常场景（如有）。", "待定", "可跳过：是", "默认：正常播放"),
    ("CW-06", "强烈情绪场景", "哭泣、呼吸急促、躯体化不适（胸闷、发抖、发冷等）的描写。", "第二～四幕，若干", "可跳过：是", "默认：正常播放"),
    ("CW-07", "关系依赖与共同消耗", "B 线中“谁也没有力气喊停”的互相消耗、互相成为不照顾自己的理由。", "第二～四幕", "可跳过：否（场次前给提示卡）", "默认：正常播放"),
    ("CW-08", "视觉强度", "屏幕闪烁、快速切换、强对比转场（若有）。", "全篇（若有）", "设置关闭", "默认关闭"),
    ("CW-09", "声音强度", "突发音效、低频环境音、耳鸣类高频音（若有）。", "全篇（若有）", "设置关闭", "正常播放"),
    ("CW-10", "其他待补", "随剧本新增的类别（如：失业 / 经济压力、家庭变故等）。", "待定", "—", "—"),
]


# ---------------------------------------------------------------------------
# L1 开场总警告（首次进入「开始」时出现；文案 = content-warning-plan 第 5 节）
# ---------------------------------------------------------------------------
screen lw_cw_intro():

    modal True
    zorder 200

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 980
        spacing 6

        text "在开始之前" size 36 font LW_FONT_SERIF color LW_INK

        viewport:
            xsize 980
            ysize 318
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 8
                xsize 940

                text "《低水位》是一部关于“带着不会消失的东西继续生活”的互动故事。它讨论心理健康：主角长期处在一种低能量的状态里，故事里会出现情绪低落、疲惫、失眠、关系中的误解与压力，以及少量关于用药和求医的日常描写。" size 20 color LW_INK
                text "个别场景会以非常克制的方式提及“撑不下去”的念头，但不会描写任何方法或过程。这些场景默认被跳过，你也可以在开始前自己决定是否观看、随时在设置里更改。" size 20 color LW_INK
                text "游戏中所有可能让你不适的场景都可以跳过，跳过不会影响故事走向，也不会被记录或评价。" size 20 color LW_INK
                text "这不是一个关于战胜疾病的故事，也没有人能替你给出答案。我们只是希望，如果你也曾经在低水位里待过——或者只是路过——这四幕能让你觉得，有人把那种日子写对了一点点。" size 20 color LW_INK
                text "如果你此刻并不想接触这些内容，完全可以现在离开。游戏随时可以停下，也不会因此少掉什么。" size 20 color LW_INK

        text "请选择你想要的体验方式：" size 20 color LW_INK

        textbutton "按推荐设置开始（最敏感的场景将显示摘要）" action [SetField(persistent, "lw_cw02_allow_play", False), SetField(persistent, "lw_cw02_summary", True), SetField(persistent, "lw_cw04_mode", "play"), Return("start")] style "lw_button" text_size 22
        textbutton "开始前查看完整内容清单" action Show("lw_cw_list") style "lw_button" text_size 22
        textbutton "我准备好了，开始" action Return("start") style "lw_button" text_size 22

        hbox:
            spacing 16
            textbutton "求助资源" action Show("lw_resources") style "lw_small_button" text_size 20
            textbutton "现在离开" action Return("leave") style "lw_small_button" text_size 20

        text "本作品不提供任何医疗建议。如果你正在经历困难，可以在“求助资源”页找到一些指引。" size 17 color LW_INK_SOFT


# ---------------------------------------------------------------------------
# L3 完整内容清单
# ---------------------------------------------------------------------------
screen lw_cw_list():

    modal True
    zorder 220

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 1040
        spacing 12

        text "内容清单（完整版）" size 38 font LW_FONT_SERIF color LW_INK

        viewport:
            xsize 1000
            ysize 480
            scrollbars "vertical"
            mousewheel True
            draggable True

            vbox:
                spacing 12
                xsize 960

                for cid, name, desc, scope, skip, mode in LW_CW_LIST:
                    vbox:
                        spacing 2
                        text "[cid!t]　[name!t]" size 24 color LW_INK
                        text "[desc!t]" size 21 color LW_INK
                        text "出现范围：[scope!t]　｜　[skip!t]　｜　[mode!t]" size 18 color LW_INK_SOFT

                null height 8
                text "明确不列入、也不会出现的内容：自伤或自杀的方法、过程与工具特写；暴力场面；血腥画面；虐待的具体描写；任何恐吓性的“发病”演出。" size 20 color LW_INK_SOFT

        textbutton "返回" action Hide("lw_cw_list") style "lw_button"


# ---------------------------------------------------------------------------
# 求助资源页（原型：未核实具体号码之前只给通用指引，不凭记忆写号码）
# ---------------------------------------------------------------------------
screen lw_resources():

    modal True
    zorder 230

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 980
        spacing 12

        text "求助资源" size 38 font LW_FONT_SERIF color LW_INK

        text "如果你正在经历困难，或者只是需要有人听你说说话，下面是一些公开可查的求助渠道。" size 21 color LW_INK
        text "（信息核实日期：2026-12-19；号码与服务时间可能调整，请以官方最新公布为准。本作品不提供医疗建议。）" size 18 color LW_INK_SOFT

        vbox:
            spacing 4
            text "全国统一心理援助热线：12356" size 25 color LW_INK
            text "国家卫生健康委协调设立的全国统一号码，提供心理咨询、心理疏导与心理危机干预；各地服务时间不同（多地 24 小时），接通后按语音提示转接所在地。" size 20 color LW_INK_SOFT

        vbox:
            spacing 4
            text "北京市心理援助热线：座机 800-810-1117 ／ 手机 010-82951332" size 25 color LW_INK
            text "设在北京回龙观医院，24 小时全年无休；座机号码免费，手机拨打按普通通话计费。外地手机也可以拨打。" size 20 color LW_INK_SOFT

        vbox:
            spacing 4
            text "希望24热线（希望SOS热线）：400-161-9995" size 25 color LW_INK
            text "民间公益志愿者热线，以危机干预与生命教育为主，7×24 小时（据主办方公开资料）。" size 20 color LW_INK_SOFT

        vbox:
            spacing 4
            text "12355 青少年服务台（共青团）：12355" size 25 color LW_INK
            text "面向青少年提供心理疏导与法律咨询等公益服务；各地服务时间不同（部分 24 小时，部分为白天），也可通过“青听益站”网络平台留言或预约。" size 20 color LW_INK_SOFT

        text "如果你或身边的人正处在紧急危险中，请立即拨打 110 或 120，或前往就近医院的急诊。" size 22 color LW_INK

        text "你不需要先证明自己“够严重”，才配得到帮助。" size 22 color LW_ACCENT

        textbutton "返回" action Hide("lw_resources") style "lw_button"


# ---------------------------------------------------------------------------
# L2 场景前提示卡：模板 A —— 1-03《九点四十》（CW-04 关系中的不理解与言语压力）
# ---------------------------------------------------------------------------
screen lw_scene_prompt_103():

    modal True
    zorder 190

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 900
        spacing 20

        text "接下来这段会涉及：关系里的催促、否定与条件式的关心（姐姐的电话）。" size 30 color LW_INK

        text "你可以继续，也可以跳过这段、只看一句摘要。跳过不会影响故事走向，也不会被记录或评价。" size 22 color LW_INK_SOFT

        hbox:
            spacing 20
            textbutton "继续" action Return("play") style "lw_button"
            textbutton "跳过这段（看一句摘要）" action Return("skip_summary") style "lw_button"

        textbutton "在设置中修改" action Show("lw_settings") style "lw_small_button" text_size 20

        if persistent.lw_timeout_skip:
            timer 15.0 action Return("skip_summary")


# ---------------------------------------------------------------------------
# L2 场景前提示卡：模板 B —— CW-02 演示占位段落（默认跳过并显示摘要）
# ---------------------------------------------------------------------------
screen lw_scene_prompt_cw02():

    modal True
    zorder 190

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 900
        spacing 20

        text "接下来这段会提到“撑不下去”的念头，不含任何方法或过程描写。" size 30 color LW_INK

        if persistent.lw_cw02_allow_play:
            text "你已在设置中允许播放这一段。你可以自己决定现在看，还是跳过。" size 22 color LW_INK_SOFT
            hbox:
                spacing 20
                textbutton "按设置跳过（显示摘要）" action Return("skip_summary") style "lw_button"
                textbutton "播放这段" action Return("play") style "lw_button"
        else:
            text "按照你当前的设置，这段将被跳过并显示一句摘要。" size 22 color LW_INK_SOFT
            if persistent.lw_cw02_summary:
                textbutton "按设置跳过（显示摘要）" action Return("skip_summary") style "lw_button"
            else:
                textbutton "按设置跳过（不看摘要）" action Return("skip_no_summary") style "lw_button"

        textbutton "在设置中修改" action Show("lw_settings") style "lw_small_button" text_size 20

        if persistent.lw_timeout_skip:
            if persistent.lw_cw02_summary:
                timer 15.0 action Return("skip_summary")
            else:
                timer 15.0 action Return("skip_no_summary")


# ---------------------------------------------------------------------------
# 跳过后的摘要卡（替代原文；不写回原文到文本历史）
# ---------------------------------------------------------------------------
screen lw_skipped_note(summary_text):

    modal True
    zorder 190

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 880
        spacing 24

        text "已跳过这段。" size 24 color LW_INK_SOFT
        text summary_text size 30 color LW_INK
        textbutton "继续" action Return(True) style "lw_button"


# ---------------------------------------------------------------------------
# 原型结束屏
# ---------------------------------------------------------------------------
screen lw_proto_end():

    modal True
    zorder 195

    add Solid(LW_PAPER)

    vbox:
        xalign 0.5
        yalign 0.5
        xsize 900
        spacing 22

        text "原型演示结束" size 46 font LW_FONT_SERIF color LW_INK

        text "你走完了 1-03《九点四十》与 CW-02 跳过机制演示。这个原型里没有任何数值、进度条、图标或提示音出现。" size 24 color LW_INK

        text "本轮只验证最小循环：一个日常场景 → 一次维持成本选择 → 一次暴露节奏选择 → 一次被理解质量反馈。" size 24 color LW_INK

        hbox:
            spacing 20
            textbutton "重新开始" action Return("restart") style "lw_button"
            textbutton "返回标题" action Return("menu") style "lw_button"


# ---------------------------------------------------------------------------
# 供生成代码调用的 label：cw_segment_begin(cat)
# 生成代码会先看 _cw_decision：skip_summary / skip_no_summary 直接跳走，play 落到原文。
# 只有“真的播放了” CW-02 段落才置 flag_cwc02_played；该 flag 不参与任何结局/变量判定。
# ---------------------------------------------------------------------------
label cw_segment_begin(cat):
    if cat == "02" and _cw_decision == "play":
        $ flag_cwc02_played = True
    return