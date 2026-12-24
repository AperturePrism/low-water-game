# 《低水位》音频分层通道 + AI 生成临时音频 / 语音接入
# 依据：03_audio/audio-plan.md（3 组 × 3 层 BGM、7 条无缝环境循环、SFX 清单）与 D-069 素材扩充包
#
# —— D-099（2026-12-22）素材打磨第十九轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     老吴 1（3-02 接电话喊“小沈——电话！你姐！”）/ 林秀兰 2（3-04 “不是头一回了，也不是最后一回。” /
#     1-05 “下回别自己动剪子……”）/ 沈青 1（3-07 “你先吃饭。……姐不问了。今天不问。”）/
#     许野 2（1-04 “好……秋天割你。” / 2-04 “哟，藏经阁肯下来了。”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 115 → 121 条）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB 151 → 157 条，目标语音 −17 LUFS，有效峰值全部 ≤ −0.5 dBFS）。
#
# —— D-096（2026-12-22）素材打磨第十六轮（全部 AI 生成 · demo 临时资产）——
#   - 语音收尾 QA（详见 03_audio/audio-qa-d096.md）：
#     1) 6 条语音做“去冗余停顿”重编（v_shen_a108_sticker 5.77→4.95s / v_shen_a201_tick 2.57→1.23s /
#        v_shen_a309_food 4.69→3.59s / v_shen_a406_wind 2.70→2.30s / v_lin_a408_buttons 2.32→1.86s /
#        v_shen_a405_light 4.93→3.47s），按实测响度重配混音增益；原 MP3 备份于 ~/LowWaterAssets/audio_src/asset-pack-v16/orig_mp3/；
#     2) 全量 108 条语音加“有效峰值 ≤ -0.5 dBFS”上限：49 条混音增益下调（其中 32 条为原本有效峰值高于 -0.1 的条目，
#        最高 v_wu_a302_slow 有效峰值 +2.7 → -0.5），不改文件、只改线性增益；有效响度 -20.2～-16.7 LUFS。
#
# —— D-095（2026-12-22）素材打磨第十五轮（全部 AI 生成 · demo 临时资产）——
#   - 音频 QA（108 条语音全量 ebur128 复测，详见 03_audio/audio-qa-d095.md）：修正 2 条既有语音的混音增益误差——
#     v_shen_a403_nosheet.mp3 −2.2 → −1.0 dB（-16.0 → −17.0）、v_shen_a403_waitmsg.mp3 −2.4 → −0.7 dB（-16.3 → −17.0）；
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     沈青 4（1-08 “贴好了。第一天，从今晚开始。十一点前睡哦” / 2-01 “今天打勾了吗？” /
#             3-09 “今天不问你。记得吃口饭。” / 4-06 “好。风大，外套穿好。”）/
#     老吴 1（1-01 “来了。”）/ 林秀兰 1（4-08 “知道了。扣子放筐里。”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 97 → 103 条；33 个剧情场景全部至少有 1 条语音 cue，零语音短场清零）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB 133 → 139 条，目标语音 −17 LUFS）。
#
# —— D-094（2026-12-22）素材打磨第十四轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     许野 3（1-07 “水退了也挺好看的” / “以前在省城修车，哪有工夫看这些……” / 2-04 “今年十月，我就走了……”）/
#     沈青 2（2-03 “哟，我就说嘛。你按表来，准没错” / 3-06 “你要是懒得出门，姐给你送过去也行。……”）/
#     老吴 1（2-03 “中午趴一会儿。别硬扛。”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 91 → 97 条；补齐 1-07 / 2-03 / 2-04 / 3-06 语音缺口）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB 127 → 133 条，目标语音 −17 LUFS）。
#
# —— D-093（2026-12-22）素材打磨第十三轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     林秀兰 3（4-04 “铺子我盘给隔壁了，月底交钥匙” / “你要不要接？” / 门口叮嘱 “路上下雨就躲一躲，别淋着”）/
#     许野 3（4-02 “最低限度的。……比没有强” / “那今天不算。……我给你打个样” / 4-05 “先吃。吃完回去睡一觉。……”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 85 → 91 条；4-04 / 4-02 / 4-05 关键节点）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB 121 → 127 条，目标语音 −17 LUFS）。
#
# —— D-092（2026-12-22）素材打磨第十二轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     老吴 2（2-03 “脸色比墙皮还白” / 3-01 “老伴儿一个人在家，腿脚不利索”）/
#     沈青 2（3-07 “你打这些勾的时候……是不是想着，只要姐看了高兴” / 2-08 “你怎么不早跟姐说”）/
#     许野 1（3-03 “我这儿有床。……你不回去也行。”）/ 林秀兰 1（4-04 “不行就不行。这不丢人。”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 79 → 85 条；2-08 / 2-03 / 3-01 / 3-03 / 3-07 / 4-04 关键节点）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB 115 → 121 条，目标语音 −17 LUFS）。
#   - BGM 正式版分 L1 基础环境层 / L2 极简旋律层 / L3 事件层，叠加播放，不做单条整曲切换。
#   - maintenance 高（>=4）时 L2 在 5 秒内缓慢 −3dB（听感上“走远了一点”），不得出现可被读出的数值提示。
#
# 当前接入的是 AI 生成 · demo 临时资产（后续打磨逐步替换；详见 00_docs/asset-manifest.md、D-055 / D-060 / D-069）：
#   - bgm_dike_a_draft.mp3：BGM-A《低水位日常》草稿（audio_pipeline R1 处理，59.4s 循环，−20.3 LUFS）。
#   - bgm_rel_b_draft.mp3：BGM-B《关系》草稿（text_to_music 生成 60s，audio_pipeline 处理，59.4s 循环）。
#     BGM-C《低水位夜》由纯标准库程序化合成（非生成式模型、非采样）双分层：bgm_night_low_l1_draft.mp3（L1 夜风 pad）
#     + bgm_night_low_l2_draft.mp3（L2 稀疏拨音）；4-06～4-08 走 bgm_l1/bgm_l2 双通道叠加，maintenance>=4 时仅 L2 缓降 3dB。
#   - amb_rain / amb_tailor / amb_alley_night / amb_dike_wind / amb_night_low_draft.mp3：5 条环境循环草稿（均经 audio_pipeline 循环/响度/真峰值处理）。
#   - sfx_sewing_draft.mp3 / sfx_buttons_draft.mp3：日常音效草稿（loudnorm 归一）。
#   - audio/voice/*.mp3：13 条角色语音草稿（text_to_audio_plus，虚构合成音色，不克隆任何真实人物；loudnorm 归一）。
#   - 草稿音频可在设置里关闭（音乐/环境/SFX 与角色语音分开开关）；全程无声也能通关。语音开启时也不替代字幕。
#   - 正式资产导入 03_audio/final/ 并登记 manifest 后，替换草稿路径并把 LW_AUDIO_AVAILABLE 置 True。
#
# —— D-089（2026-12-21）素材打磨第九轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     林秀兰 4（2-06 掀开窗帘“把门开了” / 2-06 巷口“铺子里别的没有，板凳有” / 3-04 “你不用替我把门看着” / 4-07 E-C2 “穿坏了拿回来换”）/
#     老吴 1（3-01 雨里乐了“管你两顿”）/ 许野 1（4-07 E-B2 “过年再走。过完年再说”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 61 → 67 条；2-06 / 3-04 / 4-07 关键节点）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-088（2026-12-21）素材打磨第八轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     老吴 2（3-01 涨水雨夜叮嘱“水再涨就都别管了，人先回去” / 搪瓷杯“这个你也惦记着”）/
#     许野 2（3-05 堤上“你不一定肯走” / 巷口递橘子“橘子拿着。水也带上”）/
#     林秀兰 1（4-04 交后门钥匙“下周一，九点。迟到了扣工钱”）/ 沈青 1（4-05 A 支“看灯亮了再走”），
#     按台词原文触发（LW_VOICE_TEXT_CUES 55 → 61 条；3-01 / 3-05 / 4-04 / 4-05 关键节点）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-087（2026-12-21）素材打磨第七轮（全部 AI 生成 · demo 临时资产）——
#   - amb2 第二层环境叠层扩面（不新增音频文件，复用 D-083 三条独立环境声）：
#     场景级 9 → 15（新增 1-01 清晨堤上/堤下街、1-03 示例夜、2-01 夜、2-03 梅雨、2-05 姐姐家、3-07 姐姐家）；
#     label 级新增 15 条：1-01 起段停/上堤/看江停/看人/堤沿/早市、1-03 收尾停、2-01 深夜停、
#     2-05 进厨房停/收尾回、3-04 周三街上/门口檐滴、3-05 巷口夜/上堤停/收尾巷口。
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     第一二幕高光台词（1-01 / 1-06 / 2-05 / 2-07 / 2-08），按台词原文触发（LW_VOICE_TEXT_CUES 49 → 55 条）。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-086（2026-12-21）素材打磨第六轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     沈青 2（4-03 c_yes_talk：先不贴表 / 等你消息）/ 许野 2（4-02：最低限度解释 / 每天在）/
#     林秀兰 2（4-01 门口晒太阳 / 4-04“来就是了”），按台词原文触发（LW_VOICE_TEXT_CUES 43 → 49 条）。
#   - amb2 第二层环境叠层扩面（不新增音频文件，复用 D-083 三条独立环境声）：
#     label 级新增 13 条：3-06 街上与收尾（巷口人声）、途中上堤四处停叠层、4-06 收尾经过巷口炒粉摊（人声 0.12）、
#     4-07 E-B1 / E0-B 炒粉摊（0.10）、E-C1 / E-C2 / E0-C 裁缝铺（缝纫机）、E0-common 回堤停叠层。
#   - 混音表补 6 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-084（2026-12-21）素材打磨第四轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +5（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     许野 1（3-03“这样也挺好的。谁也不用装。”）/ 沈青 2（2-08、4-03）/ 老吴 2（1-02、3-02），
#     全部按台词原文触发（LW_VOICE_TEXT_CUES 32 → 37 条）。
#   - amb2 第二层环境叠层扩面（不新增音频文件，复用 D-083 三条独立环境声）：
#     场景级 6 → 8（新增 1-04 巷口 = 巷口人声、1-05 裁缝铺 = 隔墙缝纫机）；
#     label 级新增 1-04 上楼停叠层、1-05 出铺改巷口人声、2-02 铺内各支改缝纫机、2-06 收尾缝纫机、
#     4-01 进店/门口/出铺、4-04 街上/进铺/出铺/回铺 合计 28 条。
#   - 混音表补 5 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-083（2026-12-21）素材打磨第三轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +6（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     林秀兰 2（2-02 / 4-04、4-07 E-C1 复用）/ 许野 1（3-05）/ 沈青 2（3-07）/ 老吴 1（3-01），
#     全部按台词原文触发（LW_VOICE_TEXT_CUES 26 → 32 条）。
#   - 独立第二层环境声 +3（text_to_audio_plus，audio_pipeline 无缝循环/响度处理，均登记 LW_AUDIO_DRAFT_FILES）：
#     amb_alley_voices（巷口街坊远景人声，白天、听不清词句，29.88 s）/
#     amb_sewing_far（隔墙远处缝纫机声，59.365 s）/ amb_eaves_drip（雨停后屋檐慢滴水，59.4 s）。
#     amb2 通道叠层改配这三条新文件（场景级 6 处 + label 级 3-01 / 3-02 / 3-04 / 4-05 C 支），不再复用 amb_alley_day 作叠层。
#   - 混音表补 9 条（6 条语音目标 −17 LUFS；3 条环境叠层目标 −25 LUFS）。
#
# —— D-082（2026-12-21）素材打磨第二轮（全部 AI 生成 · demo 临时资产）——
#   - 角色语音 +5（audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：
#     沈青 1（4-03）/ 林秀兰 2（2-06、4-01）/ 许野 1（3-01）/ 老吴 1（3-02），全部按台词原文触发（LW_VOICE_TEXT_CUES）。
#   - 环境第二层叠加（amb2 通道）：不新增音频文件，复用现有循环在部分室内场景低音量叠底
#     （LW_AUDIO_OVERLAY_SCENES / LW_AUDIO_OVERLAY_LABELS；label 级优先于场景级，None 表示该节点停叠层）。
#   - 混音表补 5 条语音增益（LW_AUDIO_MIX_DB，目标语音 −17 LUFS）。
#
# —— D-081（2026-12-20）素材缺口二次补齐（全部 AI 生成 · demo 临时资产）——
#   - 环境循环 +6：amb_library（图书馆）/ amb_room_day（出租屋白天）/ amb_sister_home（姐姐家）/
#     amb_alley_day（洪闸巷·堤下街白天）/ amb_flood_river（涨水期河堤）/ amb_mudflat（滩涂），均 audio_pipeline 处理。
#   - 音效 +10：sfx_pencil / sfx_book_page / sfx_phone_buzz / sfx_chopsticks / sfx_knock / sfx_scissors /
#     sfx_wood_sign / sfx_sewing_stop / sfx_bus_stop / sfx_water_lap（loudnorm 归一）。
#   - 角色语音 +14（text/audio_to_audio_plus，沿用既有虚构合成音色作参考，不克隆任何真实人物）：老吴 1、林秀兰 4、沈青 4、许野 5；
#     全部按台词原文触发（LW_VOICE_TEXT_CUES）。
#   - 未映射环境/音效的场景补齐映射；混音表按实测把新文件拉到同一档（BGM −23 / 环境 −25 / 音效 −22 / 语音 −17 LUFS）。

init 1 python:

    renpy.music.register_channel("bgm_l1", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l2", mixer="music", loop=True)
    renpy.music.register_channel("bgm_l3", mixer="music", loop=False)
    renpy.music.register_channel("amb", mixer="music", loop=True)
    renpy.music.register_channel("amb2", mixer="music", loop=True)
    renpy.music.register_channel("sfx_daily", mixer="sfx", loop=False)
    renpy.music.register_channel("voice_ai", mixer="voice", loop=False)

    # 最终音频资产（03_audio/final/）尚未导入；保持 False，避免把草稿当成正式音频。
    LW_AUDIO_AVAILABLE = False
    # AI 辅助草稿占位已接入 Ren'Py（运行期可播放，可被设置关闭）。
    LW_AUDIO_DRAFT_AVAILABLE = True

    LW_AUDIO_DRAFT_FILES = {
        "bgm_dike_a": "audio/drafts/bgm_dike_a_draft.mp3",
        "bgm_rel_b": "audio/drafts/bgm_rel_b_draft.mp3",
        "bgm_night_low_l1": "audio/drafts/bgm_night_low_l1_draft.mp3",
        "bgm_night_low_l2": "audio/drafts/bgm_night_low_l2_draft.mp3",
        "amb_rain": "audio/drafts/amb_rain_draft.mp3",
        "amb_tailor": "audio/drafts/amb_tailor_draft.mp3",
        "amb_alley_night": "audio/drafts/amb_alley_night_draft.mp3",
        "amb_dike_wind": "audio/drafts/amb_dike_wind_draft.mp3",
        "amb_night_low": "audio/drafts/amb_night_low_draft.mp3",
        "sfx_sewing": "audio/drafts/sfx_sewing_draft.mp3",
        "sfx_buttons": "audio/drafts/sfx_buttons_draft.mp3",
        "sfx_rain_umbrella": "audio/drafts/sfx_rain_umbrella_draft.mp3",
        # —— D-081 新增 ——
        "amb_library": "audio/drafts/amb_library_draft.mp3",
        "amb_room_day": "audio/drafts/amb_room_day_draft.mp3",
        "amb_sister_home": "audio/drafts/amb_sister_home_draft.mp3",
        "amb_alley_day": "audio/drafts/amb_alley_day_draft.mp3",
        "amb_flood_river": "audio/drafts/amb_flood_river_draft.mp3",
        "amb_mudflat": "audio/drafts/amb_mudflat_draft.mp3",
        "sfx_pencil": "audio/drafts/sfx_pencil_draft.mp3",
        "sfx_book_page": "audio/drafts/sfx_book_page_draft.mp3",
        "sfx_phone_buzz": "audio/drafts/sfx_phone_buzz_draft.mp3",
        "sfx_chopsticks": "audio/drafts/sfx_chopsticks_draft.mp3",
        "sfx_knock": "audio/drafts/sfx_knock_draft.mp3",
        "sfx_scissors": "audio/drafts/sfx_scissors_draft.mp3",
        "sfx_wood_sign": "audio/drafts/sfx_wood_sign_draft.mp3",
        "sfx_sewing_stop": "audio/drafts/sfx_sewing_stop_draft.mp3",
        "sfx_bus_stop": "audio/drafts/sfx_bus_stop_draft.mp3",
        "sfx_water_lap": "audio/drafts/sfx_water_lap_draft.mp3",
        # —— D-083 新增：独立第二层环境声（amb2 通道叠层专用，不占 LW_AUDIO_AMBIENCE_SCENES）——
        "amb_alley_voices": "audio/drafts/amb_alley_voices_draft.mp3",
        "amb_sewing_far": "audio/drafts/amb_sewing_far_draft.mp3",
        "amb_eaves_drip": "audio/drafts/amb_eaves_drip_draft.mp3",
    }

    # 场景 → BGM 草稿（默认 BGM-A；关系/裁缝铺/姐姐家场景用 BGM-B）
    LW_AUDIO_BGM_SCENES = {
        "a1_05": "bgm_rel_b",
        "a1_06": "bgm_rel_b",
        "a2_02": "bgm_rel_b",
        "a2_05": "bgm_rel_b",
        "a2_06": "bgm_rel_b",
        "a3_04": "bgm_rel_b",
        "a3_07": "bgm_rel_b",
        "a4_01": "bgm_rel_b",
        "a4_03": "bgm_rel_b",
        "a4_04": "bgm_rel_b",
        "a4_05": "bgm_rel_b",
        "a4_06": "bgm_night_low",
        "a4_07": "bgm_night_low",
        "a4_08": "bgm_night_low",
        "p_00": "bgm_night_low",   # 前引（D-110）：凌晨单间
    }

    # 场景 → 环境草稿（每个场景至多一条；雨 > 巷夜 > 裁缝铺 > 江堤 > 夜晚；D-081 起 33 场景 + 1-03 + CW-02 全覆盖）
    LW_AUDIO_AMBIENCE_SCENES = {
        "a1_01": "amb_dike_wind",
        "a1_02": "amb_library",
        "a1_04": "amb_alley_day",
        "a1_05": "amb_tailor",
        "a1_06": "amb_sister_home",
        "a1_07": "amb_dike_wind",
        "a1_08": "amb_dike_wind",
        "p_00": "amb_night_low",   # 前引（D-110）
        "a2_01": "amb_night_low",
        "a2_02": "amb_tailor",
        "a2_03": "amb_rain",
        "a2_04": "amb_night_low",
        "a2_05": "amb_sister_home",
        "a2_06": "amb_tailor",
        "a2_07": "amb_alley_night",
        "a2_08": "amb_room_day",
        "a2_09": "amb_night_low",
        "a3_01": "amb_flood_river",
        "a3_02": "amb_room_day",
        "a3_03": "amb_rain",
        "a3_04": "amb_alley_day",
        "a3_05": "amb_alley_night",
        "a3_06": "amb_dike_wind",
        "a3_07": "amb_sister_home",
        "a3_08": "amb_night_low",
        "a3_09": "amb_night_low",
        "a4_01": "amb_tailor",
        "a4_02": "amb_alley_night",
        "a4_03": "amb_room_day",
        "a4_04": "amb_tailor",
        "a4_05": "amb_alley_day",
        "a4_06": "amb_dike_wind",
        "a4_07": "amb_night_low",
        "a4_08": "amb_dike_wind",
        # 1-03 示例场景 / CW-02 演示
        "s_1_03": "amb_night_low",
        "s_cw02": "amb_dike_wind",
    }
    # 雨天环境草稿出现场景（兼容旧常量；2-03《梅雨》、3-03《四天》）
    LW_AUDIO_RAIN_SCENES = ("a2_03", "a3_03")
    # 场景内按 label 切换环境（4-05 同一场景内 A/B/C 三地分流，D-071；D-081 补齐 2-09 / 3-01 / 3-02 / 3-04 / 3-05 / 4-05 尾段）
    LW_AUDIO_AMBIENCE_LABELS = {
        # 2-09《蝉》：周末各自去处
        "ink_a2_09_w_a": "amb_sister_home",
        "ink_a2_09_w_b": "amb_mudflat",
        "ink_a2_09_w_c": "amb_tailor",
        "ink_a2_09_w_none": "amb_night_low",
        "ink_a2_09_tail": "amb_dike_wind",
        # 3-01《涨水》：堤上 → 图书馆门口 / 二楼整理室 → 堤下街 → 馆门口（雨由 LW_AUDIO_RAIN_LABELS 接管）→ 堤上
        "ink_a3_01_levee_morning": "amb_flood_river",
        "ink_a3_01_library_arrive": "amb_library",
        "ink_a3_01_moving_books": "amb_library",
        "ink_a3_01_noon_street": "amb_alley_day",
        "ink_a3_01_xuye_arrives": "amb_library",
        "ink_a3_01_books_with_xuye": "amb_library",
        "ink_a3_01_pause_steps": "amb_library",
        "ink_a3_01_b_honest": "amb_library",
        "ink_a3_01_b_busy": "amb_library",
        "ink_a3_01_b_silent": "amb_library",
        "ink_a3_01_tail": "amb_dike_wind",
        # 3-02《占线》：单间 → 图书馆二楼 / 馆门口 → 夜里单间
        "ink_a3_02_call2": "amb_library",
        "ink_a3_02_c2_short": "amb_library",
        "ink_a3_02_c2_explain": "amb_library",
        "ink_a3_02_c2_quiet": "amb_library",
        "ink_a3_02_call2_after": "amb_library",
        "ink_a3_02_call3": "amb_alley_day",
        "ink_a3_02_c3_short": "amb_alley_day",
        "ink_a3_02_c3_boundary": "amb_alley_day",
        "ink_a3_02_call4": "amb_night_low",
        "ink_a3_02_call4_again": "amb_night_low",
        "ink_a3_02_call4_ask": "amb_night_low",
        "ink_a3_02_c4_perform": "amb_night_low",
        "ink_a3_02_c4_honest": "amb_night_low",
        "ink_a3_02_c4_silent": "amb_night_low",
        "ink_a3_02_tail": "amb_night_low",
        # 3-04《关着的门》：单间 → 堤下街铺子门口 → 进店
        "ink_a3_04_scene_start": "amb_room_day",
        "ink_a3_04_day_one": "amb_alley_day",
        "ink_a3_04_day_two": "amb_alley_day",
        "ink_a3_04_day_three": "amb_alley_day",
        "ink_a3_04_c_knock": "amb_alley_day",
        "ink_a3_04_c_knock_1": "amb_tailor",
        "ink_a3_04_c_knock_2": "amb_tailor",
        "ink_a3_04_c_knock_0": "amb_alley_day",
        "ink_a3_04_c_leave": "amb_alley_day",
        "ink_a3_04_c_wechat": "amb_alley_day",
        "ink_a3_04_tail": "amb_alley_day",
        # 3-05《巡堤》：巷口夜 → 堤上（涨水期江声）→ 回到巷口
        "ink_a3_05_alley": "amb_alley_night",
        "ink_a3_05_on_dike": "amb_flood_river",
        "ink_a3_05_talk": "amb_flood_river",
        "ink_a3_05_c_stay": "amb_flood_river",
        "ink_a3_05_c_silent": "amb_flood_river",
        "ink_a3_05_after_choice": "amb_flood_river",
        "ink_a3_05_tail": "amb_alley_night",
        # 4-05 同一场景内按地点切换（D-071；D-081 补尾段）
        "ink_a4_05_a_start": "amb_rain",
        "ink_a4_05_ax_start": "amb_rain",
        "ink_a4_05_a_tail": "amb_night_low",
        "ink_a4_05_ax_tail": "amb_rain",
        "ink_a4_05_b_start": "amb_alley_night",
        "ink_a4_05_bx_start": "amb_alley_night",
        "ink_a4_05_b_tail": "amb_alley_night",
        "ink_a4_05_bx_tail": "amb_alley_night",
        "ink_a4_05_c_start": "amb_tailor",
        "ink_a4_05_cx_start": "amb_tailor",
        "ink_a4_05_cx_work": "amb_tailor",
        "ink_a4_05_cx_pass": "amb_tailor",
        "ink_a4_05_c_tail": "amb_tailor",
        "ink_a4_05_cx_tail": "amb_alley_day",
        # 4-07 同一场景内按结局切换环境（D-072）
        "ink_a4_07_e_a1": "amb_night_low",
        "ink_a4_07_e_a2": "amb_night_low",
        "ink_a4_07_e_b1": "amb_alley_night",
        "ink_a4_07_e_b2": "amb_night_low",
        "ink_a4_07_e_c1": "amb_tailor",
        "ink_a4_07_e_c2": "amb_tailor",
        "ink_a4_07_e0_a": "amb_night_low",
        "ink_a4_07_e0_b": "amb_alley_night",
        "ink_a4_07_e0_c": "amb_tailor",
        "ink_a4_07_e0_common": "amb_dike_wind",
    }
    # 场景内中途起雨的 label（3-01《涨水》：「傍晚五点半，天忽然黑下来，下了一阵急雨」）
    LW_AUDIO_RAIN_LABELS = ("ink_a3_01_rain_and_umbrella",)

    # —— D-082 环境第二层叠加（amb2 通道）；D-083 起改配三条独立环境文件 ——
    # 值 = (LW_AUDIO_DRAFT_FILES 的环境键, 线性音量系数)；底层仍是 LW_AUDIO_AMBIENCE_SCENES / LW_AUDIO_AMBIENCE_LABELS。
    # D-083：amb_alley_voices（巷口街坊远景人声，白天、听不清词句）/ amb_sewing_far（隔墙远处缝纫机）/
    #        amb_eaves_drip（雨停后屋檐慢滴水）；音量压到约 0.12～0.22（相对底噪再低约 13～18 dB），听感上只是背景更厚一点。
    LW_AUDIO_OVERLAY_SCENES = {
        "a1_02": ("amb_alley_voices", 0.16),   # 图书馆借阅室：门外街坊的远景人声
        "a1_04": ("amb_alley_voices", 0.14),   # 傍晚巷口（D-084 扩面）：街坊远处人声（上楼回屋后停）
        "a1_05": ("amb_sewing_far", 0.20),     # 秀兰裁缝铺（D-084 扩面）：隔墙远处缝纫机（出门后改巷口人声）
        "a2_02": ("amb_alley_voices", 0.16),   # 裁缝铺：门外巷口人声（进店后由 label 级改隔墙缝纫机，D-084）
        "a2_06": ("amb_alley_voices", 0.16),   # 裁缝铺门口：巷口人声（收尾在铺内改缝纫机，D-084）
        "a2_08": ("amb_alley_voices", 0.18),   # 单间·上午：窗外巷子
        "a4_01": ("amb_alley_voices", 0.16),   # 裁缝铺（含进店后）：门外巷子人声
        "a4_04": ("amb_alley_voices", 0.14),   # 裁缝铺工作台：门外巷子人声
        "a4_03": ("amb_alley_voices", 0.12),   # D-085 扩面：单间·上午，窗外巷子远处人声（与 2-08 同景）
        # —— D-087 扩面（1-01 / 1-03 / 2-01 / 2-03 / 2-05 / 3-07；复用同三条独立环境声）——
        "a1_01": ("amb_alley_voices", 0.10),   # 1-01 清晨安澜堤 / 堤下街：远处街坊渐渐起来的人声（屋内起段、看江由 label 级调）
        "s_1_03": ("amb_alley_voices", 0.08),   # 1-03 示例·九点四十单间夜：窗外巷子压得很低的人声
        "a2_01": ("amb_alley_voices", 0.08),   # 2-01 六月夜单间：窗外巷子夜里的人声（tail 夜深停）
        "a2_03": ("amb_alley_voices", 0.10),   # 2-03 梅雨天：雨幕里巷子远处闷着的人声
        "a2_05": ("amb_alley_voices", 0.10),   # 2-05 姐姐家周日家宴：小区楼下远处人声（进厨房停，tail 回）
        "a3_07": ("amb_alley_voices", 0.10),   # 3-07 姐姐家（澜庭小区）：周六中午楼下远处人声
    }
    LW_AUDIO_OVERLAY_LABELS = {
        # 3-01《涨水》：堤上不叠；馆门口 / 二楼 / 堤下街叠巷口远景人声；起雨之后的段落叠屋檐滴水；回堤上时停
        "ink_a3_01_levee_morning": None,
        "ink_a3_01_library_arrive": ("amb_alley_voices", 0.14),   # 馆门口沙袋边：街坊远处人声
        "ink_a3_01_moving_books": ("amb_alley_voices", 0.12),     # 二楼整理室：楼下远处人声
        "ink_a3_01_noon_street": ("amb_alley_voices", 0.16),      # 堤下街：街坊人声
        "ink_a3_01_xuye_arrives": ("amb_eaves_drip", 0.16),       # 雨停后：馆门口屋檐慢滴水
        "ink_a3_01_books_with_xuye": ("amb_eaves_drip", 0.16),
        "ink_a3_01_pause_steps": ("amb_eaves_drip", 0.16),
        "ink_a3_01_b_honest": ("amb_eaves_drip", 0.16),
        "ink_a3_01_b_busy": ("amb_eaves_drip", 0.16),
        "ink_a3_01_b_silent": ("amb_eaves_drip", 0.16),
        "ink_a3_01_rain_and_umbrella": None,   # 雨声接管前景，不再叠
        "ink_a3_01_tail": None,
        # 3-02《占线》：图书馆二楼整理室叠远景人声；回到街面/夜里单间停
        "ink_a3_02_call2": ("amb_alley_voices", 0.14),
        "ink_a3_02_call2_after": ("amb_alley_voices", 0.14),
        "ink_a3_02_call3": ("amb_alley_voices", 0.14),   # D-085：三楼整理室白天，楼下街坊远景人声
        "ink_a3_02_call4": None,
        # 3-04《关着的门》：雨后的两天叠屋檐滴水；屋里说话两段叠檐滴；tail 卷帘门半开叠隔墙缝纫机
        "ink_a3_04_day_two": ("amb_eaves_drip", 0.16),
        "ink_a3_04_day_three": ("amb_eaves_drip", 0.14),
        "ink_a3_04_c_knock_1": ("amb_eaves_drip", 0.16),
        "ink_a3_04_c_knock_2": ("amb_eaves_drip", 0.16),
        "ink_a3_04_c_knock_0": None,
        "ink_a3_04_c_leave": None,
        "ink_a3_04_c_wechat": None,
        "ink_a3_04_tail": ("amb_sewing_far", 0.22),               # 卷帘门半开：缝纫机声从铺子里传出来
        # 4-05《接住 / 没有发生》C 支：秀兰裁缝铺内叠隔墙缝纫机；cx_pass 门口路过叠巷口人声
        "ink_a4_05_c_start": ("amb_sewing_far", 0.20),
        "ink_a4_05_cx_start": ("amb_sewing_far", 0.20),
        "ink_a4_05_cx_work": ("amb_sewing_far", 0.20),
        "ink_a4_05_cx_pass": ("amb_alley_voices", 0.16),
        "ink_a4_05_c_tail": ("amb_sewing_far", 0.20),
        "ink_a4_05_cx_tail": None,
        # —— D-084 扩面：白天巷口 / 裁缝铺内 / 铺子门口（都复用 D-083 三条独立第二层环境文件）——
        "ink_a1_04_upstairs": None,                                # 1-04 上楼回屋：停巷口人声
        "ink_a1_05_leave_shop": ("amb_alley_voices", 0.14),        # 1-05 出铺子到街上：街坊人声
        "ink_a2_02_scene_start": ("amb_sewing_far", 0.20),         # 2-02 裁缝铺内（起段与各分支）：隔墙缝纫机
        "ink_a2_02_c1_yes": ("amb_sewing_far", 0.20),
        "ink_a2_02_c1_try": ("amb_sewing_far", 0.20),
        "ink_a2_02_c1_honest": ("amb_sewing_far", 0.20),
        "ink_a2_02_c1_silent": ("amb_sewing_far", 0.20),
        "ink_a2_02_tail": ("amb_alley_voices", 0.14),              # 2-02 收尾出门：回巷口人声
        "ink_a2_06_tail": ("amb_sewing_far", 0.20),                # 2-06 收尾在铺内分扣子
        "ink_a4_01_alley": ("amb_alley_voices", 0.16),             # 4-01 巷子：巷口人声
        "ink_a4_01_street": ("amb_alley_voices", 0.16),            # 4-01 街上：巷口人声
        "ink_a4_01_shop_door": ("amb_sewing_far", 0.22),           # 4-01 铺子门口：门里传出翻布声
        "ink_a4_01_inside": ("amb_sewing_far", 0.18),              # 4-01 进店
        "ink_a4_01_buttons": ("amb_sewing_far", 0.18),
        "ink_a4_01_turn": ("amb_sewing_far", 0.18),
        "ink_a4_01_stay": ("amb_sewing_far", 0.18),
        "ink_a4_01_sit": ("amb_sewing_far", 0.18),
        "ink_a4_01_tail": ("amb_alley_voices", 0.16),              # 4-01 出铺回到巷子
        "ink_a4_04_scene_start": ("amb_alley_voices", 0.14),       # 4-04 街上去铺子
        "ink_a4_04_street": ("amb_alley_voices", 0.14),
        "ink_a4_04_arrive": ("amb_sewing_far", 0.18),              # 4-04 进铺
        "ink_a4_04_offer": ("amb_sewing_far", 0.18),
        "ink_a4_04_c_take": ("amb_sewing_far", 0.18),
        "ink_a4_04_c_think": ("amb_sewing_far", 0.18),
        "ink_a4_04_c_decline": ("amb_sewing_far", 0.18),
        "ink_a4_04_tail": ("amb_alley_voices", 0.14),              # 4-04 出铺到街上
        "ink_a4_04_n_arrive": ("amb_sewing_far", 0.18),            # 4-04 N 线回铺
        "ink_a4_04_n_back": ("amb_sewing_far", 0.16),
        # —— D-085 扩面（2-09 裁缝铺 / 3-02 call3 / 4-02 炒粉摊 / 4-05 起段；复用同三条独立环境声）——
        "ink_a2_09_w_c": ("amb_sewing_far", 0.20),                 # 2-09 周末去裁缝铺：隔墙缝纫机（下午段）
        "ink_a2_09_tail": None,                                    # 2-09 收尾：停叠层
        "ink_a4_02_b_stall": ("amb_alley_voices", 0.10),           # 4-02 炒粉摊（夏夜巷口）：压低的人声远景
        "ink_a4_02_b_tail": None,                                  # 4-02 摊子收尾：停叠层
        "ink_a4_02_n_walk": None,                                  # 4-02 N 线走进巷子：停叠层
        "ink_a4_05_scene_start": ("amb_alley_voices", 0.16),       # 4-05 起段：九月末洪闸巷口，街坊人声
        "ink_a4_05_a_start": None,                                 # 4-05 A 线公交站（雨声接管）：停叠层
        "ink_a4_05_ax_start": None,
        "ink_a4_05_b_start": None,                                 # 4-05 B 线 7 号楼门口（夏夜）：停叠层
        "ink_a4_05_bx_start": None,
        # —— D-086 扩面（3-06 水退了 / 4-06 泥线 / 4-07 结局；复用同三条独立环境声）——
        "ink_a3_06_street": ("amb_alley_voices", 0.16),            # 3-06 堤下街清晨（卷帘门 / 早点摊 / 裁缝铺）：街坊远处人声
        "ink_a3_06_dike": None,                                    # 3-06 上堤：风底接管，停叠层
        "ink_a3_06_mudline": None,
        "ink_a3_06_flat": None,
        "ink_a3_06_call": None,
        "ink_a3_06_tail": ("amb_alley_voices", 0.16),              # 3-06 回到街上 / 巷子：街坊人声回来
        "ink_a4_06_tail": ("amb_alley_voices", 0.12),              # 4-06 下堤经过巷口炒粉摊：压低的人声远景
        "ink_a4_07_e_b1": ("amb_alley_voices", 0.10),              # 4-07 E-B1 巷口炒粉摊（十月夜）：压低的人声远景
        "ink_a4_07_e_c1": ("amb_sewing_far", 0.18),                # 4-07 E-C1 铺子里（半张工作台）：隔墙缝纫机
        "ink_a4_07_e_c2": ("amb_sewing_far", 0.16),                # 4-07 E-C2 铺子门口 / 里屋：隔墙缝纫机
        "ink_a4_07_e0_b": ("amb_alley_voices", 0.10),              # 4-07 E-0 B 巷口炒粉摊：压低的人声远景
        "ink_a4_07_e0_c": ("amb_sewing_far", 0.18),                # 4-07 E-0 C 铺子里：隔墙缝纫机
        "ink_a4_07_e0_common": None,                               # 4-07 E-0 收束回到安澜堤：停叠层

        # —— D-087 扩面（1-01 堤上/堤下街 · 1-03 · 2-01 · 2-05 · 3-04 · 3-05；同三条独立环境声）——
        "ink_a1_01_scene_start": None,   # 1-01 起段在单间里：不叠
        "ink_a1_01_walk_dike": ("amb_alley_voices", 0.10),   # 1-01 上堤：远处街声
        "ink_a1_01_look_river": None,   # 1-01 看江：安静，停叠层
        "ink_a1_01_look_people": ("amb_alley_voices", 0.10),   # 1-01 看堤上人来人往：街声回来
        "ink_a1_01_dike_seat": ("amb_alley_voices", 0.10),   # 1-01 堤沿坐十分钟（看江之后回到堤声）
        "ink_a1_01_walk_lane": ("amb_alley_voices", 0.14),   # 1-01 堤下街早市：街坊人声（卷帘门、馒头车、面馆）
        "ink_sample_scene_scene_end": None,   # 1-03 挂了电话，屋里静下来：停叠层
        "ink_a2_01_tail": None,   # 2-01 十一点差十分，夜深：停叠层
        "ink_a2_05_b_kitchen": None,   # 2-05 起身去厨房看汤：楼下人声远了
        "ink_a2_05_tail": ("amb_alley_voices", 0.10),   # 2-05 下午两点多准备走：楼下人声回来
        "ink_a3_04_day_one": ("amb_alley_voices", 0.14),   # 3-04 周三堤下街：雨里街坊人声
        "ink_a3_04_c_knock": ("amb_eaves_drip", 0.16),   # 3-04 门口敲门：雨停后屋檐滴水
        "ink_a3_05_alley": ("amb_alley_voices", 0.08),   # 3-05 夏夜巷口：极低的远处人声
        "ink_a3_05_on_dike": None,   # 3-05 上堤：江风与岗棚接管，停叠层
        "ink_a3_05_tail": ("amb_alley_voices", 0.08),   # 3-05 回巷子，夜深人散：极低的远处人声
    }

    # 场景内音效 label 提示（短音效，叠在环境/语音之外）
    LW_AUDIO_SFX_LABELS = {
        "ink_a4_01_stay": "sfx_sewing",
        "ink_a4_04_c_take": "sfx_buttons",
        "ink_a4_05_a_caught": "sfx_rain_umbrella",
        "ink_a4_05_c_tail": "sfx_sewing",
        "ink_a4_05_cx_work": "sfx_sewing",
        # —— D-081 新增 10 类日常音效 ——
        "ink_sample_scene_entry": "sfx_pencil",       # 1-03 用铅笔在书脊写索书号
        "ink_a1_02_scene_start": "sfx_book_page",     # 1-02 翻开旧县志
        "ink_a2_04_scene_start": "sfx_phone_buzz",    # 2-04 手机在床沿震了一下
        "ink_a1_04_upstairs": "sfx_chopsticks",       # 1-04 回屋吃炒粉
        "ink_a4_03_a_knock": "sfx_knock",             # 4-03 姐在门外敲门
        "ink_a4_01_inside": "sfx_scissors",           # 4-01 进店，裁缝剪刀
        "ink_a4_01_shop_door": "sfx_wood_sign",       # 4-01 铺子门口的木牌
        "ink_a4_04_tail": "sfx_sewing_stop",          # 4-04 收尾，缝纫机停下
        "ink_a4_05_a_start": "sfx_bus_stop",          # 4-05 A 线 3 路公交进站
        "ink_a3_01_levee_morning": "sfx_water_lap",   # 3-01 涨水期的堤脚水声
        "ink_a3_06_mudline": "sfx_water_lap",         # 3-06 水退了，看泥线
    }

    # 场景内语音草稿（AI 合成音色；挂在台词所在 knot 开头，该 knot 第一句即对应台词）
    # D-081：原 "ink_a2_06_c_asked_now" → v_lin_a206_now.mp3 已退役，改由 LW_VOICE_TEXT_CUES 的
    #        「好什么好。」… 台词原文触发 v_lin_a206_pass.mp3（避免同一句被 knot 级与 text 级两次起播）。
    LW_VOICE_CUES = {
        "ink_a3_04_c_knock_2": "audio/voice/v_lin_a304_open.mp3",
        "ink_a3_04_c_knock_1": "audio/voice/v_lin_a304_open.mp3",
        "ink_a4_04_offer": "audio/voice/v_lin_a404_offer.mp3",
        "ink_a4_04_c_take": "audio/voice/v_lin_a404_take.mp3",
        "ink_a4_04_c_think": "audio/voice/v_lin_a404_think.mp3",
        "ink_a4_04_c_decline": "audio/voice/v_lin_a404_decline.mp3",
    }
    # 台词不在 knot 第一句时，按台词原文触发语音（4-02 许野“每天十点前……”在 4 段叙述之后）
    LW_VOICE_TEXT_CUES = {
        "「每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」": "audio/voice/v_xu_a402_rule.mp3",
        "「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」": "audio/voice/v_shen_a405_catch.mp3",
        "「你姐那些话，你听不进去就不听。可你要是哪天自己的话也听不进去了，记得跟我说一声。我不劝你，我就陪你骂两句。」": "audio/voice/v_xu_a405_catch.mp3",
        "「你不用好起来，我才能叫你。你不好，也可以来。」": "audio/voice/v_lin_a405_catch.mp3",
        # 4-07 三结局核心台词（A1 / B1 / C1；E-0 各尾版复用同一原文）
        "「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」": "audio/voice/v_shen_a407_door.mp3",
        "「那就第二天再发。我又不催你。」": "audio/voice/v_xu_a407_nextday.mp3",
        "「这筐大的分得不对。」": "audio/voice/v_lin_a407_buttons.mp3",
        # —— D-081 新增 14 条（老吴 1 / 林秀兰 4 / 沈青 4 / 许野 5；均为旁白里嵌的台词原文）——
        "「你这两天脸色不大好。」老吴把饭盒盖扣上，「早饭吃了没有？」": "audio/voice/v_wu_a102_care.mp3",
        "「我住 7 号楼，一楼。」他朝身后的门洞扬了扬下巴，「许野。言午许，野外的野。」": "audio/voice/v_xu_a104_name.mp3",
        "「脸色跟布头似的。」她瞥了你一眼，「早饭吃了没有？没吃先去巷口买个包子，我不差你这两分钟。」": "audio/voice/v_lin_a105_color.mp3",
        "「先做一个月。」她顿了顿，又补了一句，「你只要做到这些，肯定就缓过来了。」": "audio/voice/v_shen_a106_month.mp3",
        "「九点。」林秀兰从台子底下抽出一块蓝布，把铁盒盖上，包好，「来不了也没事。门我开着。」": "audio/voice/v_lin_a202_door.mp3",
        "「表上的勾，这周别忘了打。」姐姐帮你把包带理好，「姐每周都看啊。」": "audio/voice/v_shen_a205_ticks.mp3",
        "「好什么好。」林秀兰笑了一声，眼角的皱纹挤在一起，「就那么过。」": "audio/voice/v_lin_a206_pass.mp3",
        "许野甩了甩手上的水，忽然想起什么似的：「对了。上回我在巷口碰见你姐，她手里捏着一张纸，边走边看边叹气。」他拧上水龙头，笑了笑，「教导主任又给你做表了？」": "audio/voice/v_xu_a207_teacher.mp3",
        "「你怕的不是我这儿。」他说，「你是怕再待下去，窗帘就拉不开了。」": "audio/voice/v_xu_a303_curtain.mp3",
        "「回去睡吧。」他说，「到了那边，我给你发个地址。我走了以后，灯我照旧亮着。你要是路过，就坐。什么时候都行。」": "audio/voice/v_xu_a305_lamp.mp3",
        "「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」": "audio/voice/v_shen_a307_afraid.mp3",
        "「姐不问你。」她说。": "audio/voice/v_shen_a308_ask.mp3",
        "「我也坐会儿。」他说。": "audio/voice/v_xu_a308_sit.mp3",
        "「我年轻的时候，也在这堤上坐到半夜过。」她捧着缸子，看着前头，没有往下解释，「坐吧。我不催你。」": "audio/voice/v_lin_a308_sit.mp3",
        # —— D-082 新增 5 条（沈青 1 / 林秀兰 2 / 许野 1 / 老吴 1；高光台词，均为旁白里嵌的台词原文）——
        "「你这周还能下楼买盐，还能在巷子里站一会儿。」她说得很慢，「姐听着，觉得这已经不算少了。」": "audio/voice/v_shen_a403_notmuch.mp3",
        "她低头看了看手里的蒲扇：「没什么好的。就那么过。衣裳破了就补。」": "audio/voice/v_lin_a206_later.mp3",
        "「我就想，开半天也是开。开半天，下午回去躺着，谁也不欠谁的。」": "audio/voice/v_lin_a401_halfday.mp3",
        "「我还以为你回你姐那儿了。」他说这话的时候语气很平常，跟问今天吃了没一样。他拧开瓶盖，喝了一口，也没看你，「没催你。就是问一声。」": "audio/voice/v_xu_a301_notpush.mp3",
        "你下楼接过话筒。老吴没走，站在旁边擦他的搪瓷杯，擦了两下，低声说：「第三回了啊，今天。」他把杯子放下，又嘟囔了一句，「你脸色不好。楼上那点活儿，慢慢干。」": "audio/voice/v_wu_a302_slow.mp3",
        # —— D-083 新增 6 条（林秀兰 2 / 许野 1 / 沈青 2 / 老吴 1；高光台词，均为旁白里嵌的台词原文）——
        "「起不来就起不来。」她说，「上午没有，就下午。我是问你，又不是给你派活。」": "audio/voice/v_lin_a202_nopush.mp3",
        "「头我不留了，台子给你留三个月。能不能干下去，看你自己。」": "audio/voice/v_lin_a407_three_months.mp3",
        "「那就再说。」他抬起头，「到时候你想回来，就回来。想换个地方，就去换个地方。反正不会比眼下更差。」": "audio/voice/v_xu_a305_anyway.mp3",
        "「姐不知道该怎么接你这句话。」她说，「姐想了两个月，就想着把这张表再画细一点。这一层，姐没想到。」": "audio/voice/v_shen_a307_dunno.mp3",
        "「姐天天打电话，天天问你打没打勾。姐以为是在帮你。」她笑了一下，笑得很短，「是不是把你逼得更紧了？」": "audio/voice/v_shen_a307_tighter.mp3",
        "「一楼靠地的，全搬。」老吴把蛇皮袋往沙袋堆上一压，拍了拍手上的沙，「合订本先搬，那些泡不起。别的书泡了还能晾，合订本泡了就是一堆纸浆。」": "audio/voice/v_wu_a301_wholefloor.mp3",
        # —— D-084 新增 5 条（许野 1 / 沈青 2 / 老吴 2；高光台词，均为旁白里嵌的台词原文）——
        "「哎。」他说，「这样也挺好的。谁也不用装。」": "audio/voice/v_xu_a303_fine.mp3",
        "「姐就不进去了。你开个门，姐搁在门口就走。」": "audio/voice/v_shen_a403_doorstep.mp3",
        "「这三天……怎么都空着？」她的声音轻下来，像怕惊着什么，「怎么了？」": "audio/voice/v_shen_a208_empty.mp3",
        "「催什么。」老吴吹了吹杯口的枸杞，「书架还没刷漆呢。说是九月搬，我看悬。搬过去也好，那边窗户大。」": "audio/voice/v_wu_a102_shelf.mp3",
        "老吴把搪瓷杯端起来，慢悠悠地说了一句：「你姐啊，是真心疼你。」": "audio/voice/v_wu_a302_heart.mp3",
        # —— D-085 新增 6 条（林秀兰 3 / 许野 1 / 沈青 1 / 老吴 1；高光台词，均为旁白里嵌的台词原文）——
        "「怕就对了。」她扯了扯嘴角，「我又不是铁打的。你也不是。」": "audio/voice/v_lin_a304_afraid.mp3",
        "「牌子还是那块牌子。挂出去，是给外头的人看的。收回来，是给我自己看的。今天不挂了——不挂，也不代表以后用不着它。」": "audio/voice/v_lin_a401_sign.mp3",
        "她把线板翻了个面，接着绕：「比划粉好。划粉一擦就没了，灰线在那儿，你什么时候看，它都在那儿。」": "audio/voice/v_lin_a206_chalk.mp3",
        "「回去吧。」他说，「我这儿又不是搬走。面还有，想吃就过来。」": "audio/voice/v_xu_a303_back.mp3",
        "「可上回你把话说到那个份上，姐回去也想了。姐再急，也不能替你把日子过了。」": "audio/voice/v_shen_a403_days.mp3",
        "「你近什么近。」老吴把伞往回推，「你比我还远一站。」": "audio/voice/v_wu_a301_umbrella.mp3",
        # —— D-086 新增 6 条（沈青 2 / 许野 2 / 林秀兰 2；第四幕高光台词，均为旁白里嵌的台词原文）——
        "「行。先不贴。」她说得很干脆，说完又停了停，像在习惯这三个字，「姐拿回去，收抽屉里。哪天你想贴了，跟姐说。你不说，姐不贴。」": "audio/voice/v_shen_a403_nosheet.mp3",
        "「……成。」她点头，点得很慢，「姐等你消息。你不发，姐就不来。」": "audio/voice/v_shen_a403_waitmsg.mp3",
        "「我不问你在干嘛，也不问你这天过得怎么样。你就发一个字。我回一个字。证明一下今天这人还在，就行。」": "audio/voice/v_xu_a402_explain.mp3",
        "「我这边反正每天都在。你哪天想起来了，发个‘在’就行。隔三天五天，都没事。」": "audio/voice/v_xu_a402_always.mp3",
        "「你要是不想说话，就不说。坐着看外头也行。门口那点太阳，一会儿就晒到台阶上了。」": "audio/voice/v_lin_a401_sun.mp3",
        "「别跟我说你会好好干。」她弯腰把纸箱往边上挪，「来就是了。」": "audio/voice/v_lin_a404_come.mp3",
        # —— D-087 新增 6 条（沈青 4 / 许野 2；第一二幕高光台词，均为旁白里嵌的台词原文）——
        "「姐想了好几天。」她的声音低下来，拿手把碎发别到耳后，「你听姐说。不用一下子全做到。你按表来，一条一条打勾，别的都不用想。」": "audio/voice/v_shen_a106_plan.mp3",
        "「冰箱里那张表，姐回头贴一张。」她站在门口说，一手扶着门，「跟你包里那张一样的。姐也打勾。」": "audio/voice/v_shen_a106_tick.mp3",
        "她拿起筷子，又放下。看了你一会儿，声音放低了：「那……先吃饭。今天不说这个。」": "audio/voice/v_shen_a205_notalk.mp3",
        "「它也不急。」他笑了一声，嘴角露出一点虎牙，「咱俩谁也不问谁。」": "audio/voice/v_xu_a207_cat.mp3",
        "「我是说下了班，还有周末。」他把扳手放下，手背蹭了蹭额头，蹭出一道黑印，「以前还看你在堤上骑车、洗床单，现在窗帘一天拉到晚的。」": "audio/voice/v_xu_a207_curtain.mp3",
        "她没有看你的反应，低着头，看着自己的手：「你不是懒。你是怕姐。」": "audio/voice/v_shen_a208_notlazy.mp3",
        # —— D-088 新增 6 条（老吴 2 / 许野 2 / 林秀兰 1 / 沈青 1；3-01 / 3-05 / 4-04 / 4-05 关键节点，均为旁白里嵌的台词原文）——
        "老吴看看你，又看看雨，最后没再争。他撑着伞下了台阶，走出去几步，回头喊：「门关严。水再涨就都别管了，人先回去！」走了几步，又补了一句，「你那脸色，回去早点睡。」": "audio/voice/v_wu_a301_earlysleep.mp3",
        "「哟。」老吴抬头看了一眼，笑了，「这个你也惦记着。」": "audio/voice/v_wu_a301_cup.mp3",
        "「行。」他说，「上回你说不想再那样待下去的时候，我就想过，你不一定肯走。」": "audio/voice/v_xu_a305_stay.mp3",
        "许野在巷口停下，把塑料袋递给你：「橘子拿着。水也带上。」": "audio/voice/v_xu_a305_oranges.mp3",
        "「后门的。晚上你走的时候从后门锁，不用绕到前头来。」她把钥匙放在台面上，推到你手边，「下周一，九点。迟到了扣工钱。」": "audio/voice/v_lin_a404_key.mp3",
        "「我站一会儿。看灯亮了再走。」": "audio/voice/v_shen_a405_light.mp3",
        # —— D-089 新增 6 条（林秀兰 4 / 老吴 1 / 许野 1；2-06 / 3-04 / 4-07 关键节点，均为旁白里嵌的台词原文）——
        "「后来有一天，我掀开窗帘看了一眼，巷子里有人出摊，有人买菜。我就想，再待下去，人要发霉了。第二天，我把这扇门开了。」": "audio/voice/v_lin_a206_curtain.mp3",
        "走到巷口，她在身后说了一句：「下回来，不用挑有活的时候。来坐也行。铺子里别的没有，板凳有。」": "audio/voice/v_lin_a206_bench.mp3",
        "「我也有躺在床上起不来的时候。这三天牌挂着，你就当我也歇了三天。歇够了我自己会开门。不用你替我看门。」": "audio/voice/v_lin_a304_doorwatch.mp3",
        "「穿坏了拿回来换。」": "audio/voice/v_lin_a407_hem.mp3",
        "老吴在雨里乐了：「管。管你两顿。」": "audio/voice/v_wu_a301_meals.mp3",
        "「那个，我可能过年再走。过完年再说。」": "audio/voice/v_xu_a407_newyear.mp3",
        # —— D-090 新增 6 条（林秀兰 4 / 沈青 1 / 许野 1；2-09 / 3-04 / 4-01 关键节点，均为旁白里嵌的台词原文）——
        "「下周三进一批新扣子，」她拔了电熨斗的插头，「你要是有空，来帮我点点数。没空也没事。」": "audio/voice/v_lin_a209_buttons.mp3",
        "「我三十多岁那年，也在屋里坐了两个月。」她慢慢地说，「后来我就想，能不能开半天是一半天。开得了就开，开不了，就挂那块牌子。」": "audio/voice/v_lin_a304_halfday.mp3",
        "「没事。就是腰疼。歇两天。」她抬手掩了一下嘴，像打了个呵欠，「你回吧。我这儿没事。」": "audio/voice/v_lin_a304_tired.mp3",
        "走的时候，姐姐追到楼道口，往你手里塞了一只保鲜盒，里头是大半锅剩汤：「下礼拜再来。」": "audio/voice/v_shen_a209_soup.mp3",
        "「螺蛳我会炒。」他想了想，「别的就不会了。」": "audio/voice/v_xu_a209_spiral.mp3",
        "「站在外头做什么。」林秀兰的声音从半拉的卷帘门底下传出来，哑的，像砂纸轻轻蹭过木头，「进来。门别往上推了，就这么开着。」": "audio/voice/v_lin_a401_door.mp3",
        # —— D-091 新增 6 条（林秀兰 2 / 沈青 1 / 许野 3；4-01 / 4-04 / 1-06 / 2-07 / 4-02 关键节点，均为旁白里嵌的台词原文）——
        "「开了四天了。」林秀兰把热水瓶搁回脚边，「那天歇够了，就把门拉起来了。头一天只开了半个上午。坐不住，腰跟断了似的。」": "audio/voice/v_lin_a401_rested.mp3",
        "「铺子盘了，我正好歇歇。你也别把这事想得多大。」": "audio/voice/v_lin_a404_shop.mp3",
        "「姐不是非要你按这个来。」她过了一会儿才说，声音低下去，「姐就是……总得干点什么。」": "audio/voice/v_shen_a106_nottable.mp3",
        "「哦，我不是说窗帘。就是随口一问。」他低下头，继续拧螺丝，「你别往心里去。」": "audio/voice/v_xu_a207_notcurtain.mp3",
        "「我不是要查你岗。」他补了一句，声音放轻，「就是……有个动静。」": "audio/voice/v_xu_a402_guard.mp3",
        "「那什么。」他顿了顿，像是想说什么，末了只说，「回去路上慢点。巷口那盏路灯坏了几天了，黑。」": "audio/voice/v_xu_a402_dark.mp3",
        # —— D-092 新增 6 条（老吴 2 / 沈青 2 / 许野 1 / 林秀兰 1；均为旁白里嵌的台词原文）——
        "「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」": "audio/voice/v_wu_a203_pale.mp3",
        "老吴看了看表，又看了看外头的雨：「我得回去一趟。老伴儿一个人在家，腿脚不利索。」": "audio/voice/v_wu_a301_wife.mp3",
        "「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」": "audio/voice/v_shen_a307_ask.mp3",
        "「你怎么……」她的声音有点哑，「你怎么不早跟姐说。」": "audio/voice/v_shen_a208_hoarse.mp3",
        "「我这儿有床。……你不回去也行。」": "audio/voice/v_xu_a303_bed.mp3",
        "「不行就不行。这不丢人。」": "audio/voice/v_lin_a404_noshame.mp3",
        # —— D-093 新增 6 条（林秀兰 3 / 许野 3；4-04 / 4-02 / 4-05 关键节点，均为原文整句）——
        "「铺子我盘给隔壁了，月底交钥匙。」": "audio/voice/v_lin_a404_close.mp3",
        "「你要不要接？」她问。": "audio/voice/v_lin_a404_ask.mp3",
        "你站起来说走。林秀兰把你送到门口，说：「路上下雨就躲一躲，别淋着。」": "audio/voice/v_lin_a404_rain.mp3",
        "「最低限度的。」他说，「比没有强。」": "audio/voice/v_xu_a402_min.mp3",
        "「先吃。吃完回去睡一觉。有什么事，明天再说。人吃饱了，事儿就小一点。」": "audio/voice/v_xu_a405_eat.mp3",
        "「那今天不算。」他说，「从明天开始。十点前。我给你打个样。」": "audio/voice/v_xu_a402_sample.mp3",
        # —— D-094 新增 6 条（许野 3 / 沈青 2 / 老吴 1；1-07 / 2-03 / 2-04 / 3-06，均为原文整句）——
        "「水退了也挺好看的。」许野说。": "audio/voice/v_xu_a107_view.mp3",
        "「以前在省城修车，」他站起来，把螺壳随手递给你，「哪有工夫看这些。回来这三年，大水没见着几回，滩涂倒是年年看好几遍。」": "audio/voice/v_xu_a107_repair.mp3",
        "「今年十月，我就走了。」他说，「去云南。那边有个修摩托的改装店，包吃住。」": "audio/voice/v_xu_a204_leave.mp3",
        "「中午趴一会儿。别硬扛。」": "audio/voice/v_wu_a203_noon.mp3",
        "「哟，」姐姐的声音亮了起来，「我就说嘛。你按表来，准没错。」": "audio/voice/v_shen_a203_table.mp3",
        "「你要是懒得出门，姐给你送过去也行。」她说得很快，像怕你拒绝，又像在给你留一条后路，「不过你要是愿意来——」": "audio/voice/v_shen_a306_deliver.mp3",
        # —— D-095 新增 6 条（沈青 4 / 老吴 1 / 林秀兰 1；补齐 1-01 / 1-08 / 2-01 / 3-09 / 4-06 / 4-08，均为原文整句）——
        "「来了。」他说。": "audio/voice/v_wu_a101_arrive.mp3",
        "「贴好了。第一天，从今晚开始。十一点前睡哦。」": "audio/voice/v_shen_a108_sticker.mp3",
        "「今天打勾了吗？」": "audio/voice/v_shen_a201_tick.mp3",
        "姐姐：「今天不问你。记得吃口饭。」": "audio/voice/v_shen_a309_food.mp3",
        "过了一会儿，姐姐回：「好。风大，外套穿好。」没有问走了多久，没有问和谁，也没有问表。": "audio/voice/v_shen_a406_wind.mp3",
        "林秀兰回得很短：“知道了。扣子放筐里。”": "audio/voice/v_lin_a408_buttons.mp3",
            # —— D-097 新增 6 条（2026-12-22；老吴 2 / 沈青 2 / 许野 1 / 林秀兰 1）——
        "「那就慢慢过。」": "audio/voice/v_wu_a102_slow.mp3",
        "「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」": "audio/voice/v_wu_a203_rain.mp3",
        "「姐今天不让你补。」她说，「也不问你哪几格是真的。你不想说，就先不说。」": "audio/voice/v_shen_a307_nopatch.mp3",
        "「姐把那张表收起来了。」她说，「没往你门上贴。你要是……你要是哪天觉得能行，跟姐说一声。不行就算了。」": "audio/voice/v_shen_a403_table.mp3",
        "「睡一觉，明天就缓过来了。你就是累的。」": "audio/voice/v_xu_a303_rest.mp3",
        "有回你分完最后一格，她把老花镜摘下来，说：“明天那筐大的，你早点来。”": "audio/voice/v_lin_a408_early.mp3",
        # —— D-098 新增 6 条（老吴 6；1-02 / 3-01，均为原文整句）——
        "「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」": "audio/voice/v_wu_a102_inventory.mp3",
        "吃完，老吴说：「下午有个小孩老来问那套《十万个为什么》，你帮着看看。」": "audio/voice/v_wu_a102_kid.mp3",
        "「嗯。」他把搪瓷杯里最后一口水喝完，「明天那批旧书还过不完？」": "audio/voice/v_wu_a102_unfinished.mp3",
        "「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」": "audio/voice/v_wu_a301_coming.mp3",
        "十点多，二楼的旧书整理室已经码起了一排小山。合订本按年份，报纸按月份，斜着靠稳，压上镇纸。老吴上来瞧了一眼，数了数，说：「行。比我自己摆得齐。」": "audio/voice/v_wu_a301_tidy.mp3",
        "「早上出门天好。忘了。」": "audio/voice/v_wu_a301_forgot.mp3",
        # —— D-099 新增 6 条（老吴 1 / 林秀兰 2 / 沈青 1 / 许野 2；均为原文整句）——
        "老吴接起来，「喂」了一声，仰着头朝楼上喊：「小沈——电话！你姐！」": "audio/voice/v_wu_a302_call.mp3",
        "「不是头一回了，也不是最后一回。」": "audio/voice/v_lin_a304_nottwice.mp3",
        "「下回别自己动剪子。衣裳不比别的，剪错了，接不回去。」": "audio/voice/v_lin_a105_scissors.mp3",
        "「你先吃饭。」她说，「姐不问了。今天不问。」": "audio/voice/v_shen_a307_firsteat.mp3",
        "「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」": "audio/voice/v_xu_a104_autumn.mp3",
        "「哟，藏经阁肯下来了。」": "audio/voice/v_xu_a204_archives.mp3",
}

    # —— D-075 混音表：把草稿音频的实测响度拉到同一档 ——
    # 只做线性增益（relative_volume），不改文件、不重编码、不破坏循环接缝。
    # 实测（ebur128，2026-12-20）与目标：
    #   BGM -23 LUFS（BGM-C 的 L1/L2 保持原有 1.1 dB 层差） / 环境 -25 LUFS / 音效 -22 LUFS / 语音 -17 LUFS
    LW_AUDIO_MIX_DB = {
        # D-111 人物卡语音（已按 loudnorm+limiter 处理，混音不再加减）
        "audio/voice/v_shen_cast_table.mp3": 0.0,
        "audio/voice/v_xu_cast_tube.mp3": 0.0,
        "audio/voice/v_lin_cast_buttons.mp3": 0.0,
        "audio/voice/v_wu_cast_cards.mp3": 0.0,
        "audio/drafts/bgm_dike_a_draft.mp3": -2.7,        # -20.3 → -23.0
        "audio/drafts/bgm_rel_b_draft.mp3": -3.1,         # -19.9 → -23.0
        "audio/drafts/bgm_night_low_l1_draft.mp3": 0.9,   # -23.9 → -23.0
        "audio/drafts/bgm_night_low_l2_draft.mp3": 0.9,   # -25.0 → -24.1（与 L1 同步，保留层差）
        "audio/drafts/amb_alley_night_draft.mp3": -3.0,   # -22.0 → -25.0
        "audio/drafts/amb_dike_wind_draft.mp3": -3.2,     # -21.8 → -25.0
        "audio/drafts/amb_night_low_draft.mp3": -3.0,     # -22.0 → -25.0
        "audio/drafts/amb_rain_draft.mp3": -2.7,          # -22.3 → -25.0
        "audio/drafts/amb_tailor_draft.mp3": 0.0,         # -25.0 → -25.0
        "audio/drafts/sfx_buttons_draft.mp3": -1.7,       # -20.3 → -22.0
        "audio/drafts/sfx_rain_umbrella_draft.mp3": -0.6, # -21.4 → -22.0
        "audio/drafts/sfx_sewing_draft.mp3": -1.8,        # -20.2 → -22.0
        "audio/voice/v_lin_a304_open.mp3": -1.1,           # -17.2 → -18.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a404_decline.mp3": -1.8,       # -15.2 → -17.0
        "audio/voice/v_lin_a404_offer.mp3": -1.9,         # -15.1 → -17.0
        "audio/voice/v_lin_a404_take.mp3": -0.6,           # -17.4 → -18.0；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a404_think.mp3": -1.2,           # -16.1 → -17.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a405_catch.mp3": -1.8,           # -15.8 → -17.6；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a407_buttons.mp3": -0.8,           # -16.4 → -17.2；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a405_catch.mp3": -2.7,           # -15.4 → -18.1；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a407_door.mp3": -1.5,           # -16.9 → -18.4；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a402_rule.mp3": -0.9,           # -18.4 → -19.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a405_catch.mp3": -1.7,           # -16.3 → -18.0；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a407_nextday.mp3": -2.3,        # -14.7 → -17.0
        # —— D-081 新增 30 条（2026-12-20 实测 ebur128）——
        "audio/drafts/amb_alley_day_draft.mp3": -3.0,     # -22.0 → -25.0
        "audio/drafts/amb_flood_river_draft.mp3": -3.2,   # -21.8 → -25.0
        "audio/drafts/amb_library_draft.mp3": -3.0,       # -22.0 → -25.0
        "audio/drafts/amb_mudflat_draft.mp3": -3.1,       # -21.9 → -25.0
        "audio/drafts/amb_room_day_draft.mp3": -3.1,      # -21.9 → -25.0
        "audio/drafts/amb_sister_home_draft.mp3": -2.7,   # -22.3 → -25.0
        "audio/drafts/sfx_book_page_draft.mp3": 5.5,      # -27.5 → -22.0
        "audio/drafts/sfx_bus_stop_draft.mp3": -1.0,      # -21.0 → -22.0
        "audio/drafts/sfx_chopsticks_draft.mp3": -2.0,    # -20.0 → -22.0
        "audio/drafts/sfx_knock_draft.mp3": -0.4,         # -21.6 → -22.0
        "audio/drafts/sfx_pencil_draft.mp3": 2.8,         # -24.8 → -22.0
        "audio/drafts/sfx_phone_buzz_draft.mp3": -1.6,    # -20.4 → -22.0
        "audio/drafts/sfx_scissors_draft.mp3": -0.2,      # -21.8 → -22.0
        "audio/drafts/sfx_sewing_stop_draft.mp3": -1.8,   # -20.2 → -22.0
        "audio/drafts/sfx_water_lap_draft.mp3": -3.1,     # -18.9 → -22.0
        "audio/drafts/sfx_wood_sign_draft.mp3": 0.8,      # -22.8 → -22.0
        "audio/voice/v_lin_a105_color.mp3": -0.8,         # -16.2 → -17.0
        "audio/voice/v_lin_a202_door.mp3": -2.7,          # -14.3 → -17.0
        "audio/voice/v_lin_a206_pass.mp3": -1.4,           # -16.4 → -17.8；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a308_sit.mp3": 0.2,            # -17.2 → -17.0
        "audio/voice/v_shen_a106_month.mp3": -1.6,        # -15.4 → -17.0
        "audio/voice/v_shen_a205_ticks.mp3": -0.8,        # -16.2 → -17.0
        "audio/voice/v_shen_a307_afraid.mp3": -1.2,       # -15.8 → -17.0
        "audio/voice/v_shen_a308_ask.mp3": -0.6,          # -16.4 → -17.0
        "audio/voice/v_wu_a102_care.mp3": -1.5,           # -15.8 → -17.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a104_name.mp3": -2.2,           # -14.8 → -17.0
        "audio/voice/v_xu_a207_teacher.mp3": -1.7,           # -16.3 → -18.0；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a303_curtain.mp3": -1.8,           # -16.2 → -18.0；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a305_lamp.mp3": -1.9,           # -16.5 → -18.4；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a308_sit.mp3": -0.6,            # -16.4 → -17.0
        # —— D-082 新增 5 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_shen_a403_notmuch.mp3": -1.0,      # -16.0 → -17.0
        "audio/voice/v_lin_a206_later.mp3": -2.2,           # D-109 重生成：-14.8 → -17.0
        "audio/voice/v_lin_a401_halfday.mp3": -1.5,           # -16.4 → -17.9；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a301_notpush.mp3": -2.0,        # -15.0 → -17.0
        "audio/voice/v_wu_a302_slow.mp3": -1.6,           # -18.6 → -20.2；D-096 峰值 ≤ -0.5（-0.5）
        # —— D-083 新增 9 条（2026-12-21 实测 ebur128；语音 6 + 环境叠层 3）——
        "audio/voice/v_lin_a202_nopush.mp3": -1.2,        # -15.8 → -17.0
        "audio/voice/v_lin_a407_three_months.mp3": -0.4,           # -16.7 → -17.1；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a305_anyway.mp3": -1.8,           # -16.5 → -18.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a307_dunno.mp3": -1.2,           # D-109 重生成：-15.8 → -17.0；峰值 -1.5
        "audio/voice/v_shen_a307_tighter.mp3": -3.0,      # -14.0 → -17.0
        "audio/voice/v_wu_a301_wholefloor.mp3": -1.1,           # -16.5 → -17.6；D-096 峰值 ≤ -0.5（-0.5）
        "audio/drafts/amb_alley_voices_draft.mp3": -5.3,  # -19.7 → -25.0
        "audio/drafts/amb_sewing_far_draft.mp3": -5.0,    # -20.0 → -25.0
        "audio/drafts/amb_eaves_drip_draft.mp3": -4.0,    # -21.0 → -25.0
        # —— D-084 新增 5 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_xu_a303_fine.mp3": -3.4,           # -13.6 → -17.0
        "audio/voice/v_shen_a403_doorstep.mp3": -2.5,     # -14.5 → -17.0
        "audio/voice/v_shen_a208_empty.mp3": -1.5,        # -15.5 → -17.0
        "audio/voice/v_wu_a102_shelf.mp3": -0.9,           # -16.7 → -17.6；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_wu_a302_heart.mp3": -0.8,           # -16.3 → -17.1；D-096 峰值 ≤ -0.5（-0.5）
        # —— D-085 新增 6 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_lin_a304_afraid.mp3": -3.5,           # -13.5 → -17.0
        "audio/voice/v_lin_a401_sign.mp3": -1.7,           # -15.7 → -17.4；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a206_chalk.mp3": -1.4,           # -15.6 → -17.0
        "audio/voice/v_xu_a303_back.mp3": -2.1,           # -14.9 → -17.0
        "audio/voice/v_shen_a403_days.mp3": -1.6,           # -15.4 → -17.0
        "audio/voice/v_wu_a301_umbrella.mp3": -2.3,           # -14.7 → -17.0
        # —— D-086 新增 6 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_shen_a403_nosheet.mp3": -1.1,           # D-109 重生成：-16.9 → -18.0；峰值 -0.5
        "audio/voice/v_shen_a403_waitmsg.mp3": -1.6,           # -16.3 → -17.9；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a402_explain.mp3": -1.7,           # -16.5 → -18.2；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a402_always.mp3": -1.5,           # D-109 重生成：-15.9 → -17.4；峰值 -0.5
        "audio/voice/v_lin_a401_sun.mp3": -1.5,           # -16.8 → -18.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a404_come.mp3": -1.1,          # -15.9 → -17.0
        # —— D-087 新增 6 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_shen_a106_plan.mp3": -1.9,      # -15.1 → -17.0
        "audio/voice/v_shen_a106_tick.mp3": -0.7,      # -16.3 → -17.0
        "audio/voice/v_shen_a205_notalk.mp3": -1.1,      # -15.9 → -17.0
        "audio/voice/v_xu_a207_cat.mp3": -1.6,           # -16.5 → -18.1；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a207_curtain.mp3": -1.6,           # -16.6 → -18.2；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a208_notlazy.mp3": -0.6,      # -16.4 → -17.0
        # —— D-088 新增 6 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_wu_a301_earlysleep.mp3": -1.6,           # -15.7 → -17.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_wu_a301_cup.mp3": -1.6,             # -15.4 → -17.0
        "audio/voice/v_xu_a305_stay.mp3": -0.8,           # -16.7 → -17.5；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a305_oranges.mp3": -2.6,         # -14.4 → -17.0
        "audio/voice/v_lin_a404_key.mp3": -1.7,           # -15.4 → -17.1；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a405_light.mp3": -2.8,           # -14.2 → -17.0；D-096 峰值 ≤ -0.5（-1.4）
        # —— D-089 新增 6 条（2026-12-21 实测 ebur128）——
        "audio/voice/v_lin_a206_curtain.mp3": -1.2,           # -16.4 → -17.6；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a206_bench.mp3": -2.0,          # -15.0 → -17.0
        "audio/voice/v_lin_a304_doorwatch.mp3": -1.6,           # D-109 重生成：-15.8 → -17.4；峰值 -0.5
        "audio/voice/v_lin_a407_hem.mp3": -0.6,            # -16.4 → -17.0
        "audio/voice/v_wu_a301_meals.mp3": -0.6,           # -16.4 → -17.0
        "audio/voice/v_xu_a407_newyear.mp3": -1.5,         # -15.5 → -17.0
        # —— D-090 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_lin_a209_buttons.mp3": 0.2,          # -17.2 → -17.0
        "audio/voice/v_lin_a304_halfday.mp3": -1.5,           # -16.3 → -17.8；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a304_tired.mp3": -1.6,           # -16.1 → -17.7；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a209_soup.mp3": -1.1,           # -15.9 → -17.0
        "audio/voice/v_xu_a209_spiral.mp3": -0.7,           # -16.3 → -17.0
        "audio/voice/v_lin_a401_door.mp3": -2.2,            # -14.8 → -17.0
        # —— D-091 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_lin_a401_rested.mp3": -1.7,           # -15.6 → -17.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a404_shop.mp3": -0.8,           # -16.5 → -17.3；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a106_nottable.mp3": -0.6,       # -16.4 → -17.0
        "audio/voice/v_xu_a207_notcurtain.mp3": -0.2,       # -16.8 → -17.0
        "audio/voice/v_xu_a402_guard.mp3": -1.6,           # -16.2 → -17.8；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a402_dark.mp3": -1.6,             # -15.4 → -17.0
        # —— D-092 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_wu_a203_pale.mp3": -3.2,             # -13.8 → -17.0
        "audio/voice/v_wu_a301_wife.mp3": -1.6,           # -16.2 → -17.8；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a307_ask.mp3": -2.9,           # -15.1 → -18.0；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a208_hoarse.mp3": -0.6,         # -16.4 → -17.0
        "audio/voice/v_xu_a303_bed.mp3": -4.5,              # -12.5 → -17.0
        "audio/voice/v_lin_a404_noshame.mp3": -0.6,         # -16.4 → -17.0
        # —— D-093 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_lin_a404_close.mp3": -1.2,           # -16.0 → -17.2；D-096 峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a404_ask.mp3": -0.6,             # -16.4 → -17.0
        "audio/voice/v_lin_a404_rain.mp3": -2.3,            # -14.7 → -17.0
        "audio/voice/v_xu_a402_min.mp3": -3.0,              # -14.0 → -17.0
        "audio/voice/v_xu_a405_eat.mp3": -0.8,              # -16.2 → -17.0
        "audio/voice/v_xu_a402_sample.mp3": -1.5,           # -15.5 → -17.0
        # —— D-094 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_xu_a107_view.mp3": -0.6,             # -16.4 → -17.0
        "audio/voice/v_xu_a107_repair.mp3": -0.6,           # -16.4 → -17.0
        "audio/voice/v_xu_a204_leave.mp3": -1.0,            # -16.0 → -17.0
        "audio/voice/v_wu_a203_noon.mp3": -0.6,             # -16.4 → -17.0
        "audio/voice/v_shen_a203_table.mp3": -1.0,          # -16.0 → -17.0
        "audio/voice/v_shen_a306_deliver.mp3": -1.5,        # -15.5 → -17.0
        # —— D-095 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_wu_a101_arrive.mp3": -0.6,           # -16.4 → -17.0
        "audio/voice/v_shen_a108_sticker.mp3": -1.6,           # -15.4 → -17.0；D-096 峰值 ≤ -0.5（-1.1）
        "audio/voice/v_shen_a201_tick.mp3": -0.3,           # -16.7 → -17.0；D-096 峰值 ≤ -0.5（-3.6）
        "audio/voice/v_shen_a309_food.mp3": -3.2,           # -13.8 → -17.0；D-096 峰值 ≤ -0.5（-1.6）
        "audio/voice/v_shen_a406_wind.mp3": -0.2,           # -16.8 → -17.0；D-096 峰值 ≤ -0.5（-3.0）
        "audio/voice/v_lin_a408_buttons.mp3": -0.3,           # -16.7 → -17.0；D-096 峰值 ≤ -0.5（-1.9）
            # —— D-097 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_wu_a102_slow.mp3": -1.5,             # -16.8 → -18.3；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_wu_a203_rain.mp3": -1.7,             # -15.3 → -17.0；峰值 ≤ -0.5（-1.4）
        "audio/voice/v_shen_a307_nopatch.mp3": -0.8,        # -16.8 → -17.6；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_shen_a403_table.mp3": -1.2,          # -15.8 → -17.0；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a303_rest.mp3": -3.1,             # -13.9 → -17.0；峰值 ≤ -0.5（-1.4）
        "audio/voice/v_lin_a408_early.mp3": -0.6,           # -16.4 → -17.0；峰值 ≤ -0.5（-2.2）
        # —— D-098 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_wu_a102_inventory.mp3": -1.1,       # -16.3 → -17.4；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_wu_a102_kid.mp3": -0.6,             # -16.4 → -17.0；峰值 ≤ -0.5（-0.7）
        "audio/voice/v_wu_a102_unfinished.mp3": -0.6,      # -16.4 → -17.0；峰值 ≤ -0.5（-2.6）
        "audio/voice/v_wu_a301_coming.mp3": -0.6,          # -16.4 → -17.0；峰值 ≤ -0.5（-2.0）
        "audio/voice/v_wu_a301_tidy.mp3": -0.6,            # -16.4 → -17.0；峰值 ≤ -0.5（-1.0）
        "audio/voice/v_wu_a301_forgot.mp3": -0.6,          # -16.4 → -17.0；峰值 ≤ -0.5（-1.2）
        # —— D-099 新增 6 条（2026-12-22 实测 ebur128）——
        "audio/voice/v_wu_a302_call.mp3": 2.0,             # -19.0 → -17.0；峰值 ≤ -0.5（-3.8）
        "audio/voice/v_lin_a304_nottwice.mp3": 1.5,        # -19.9 → -18.4；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_lin_a105_scissors.mp3": 2.9,        # -19.9 → -17.0；峰值 ≤ -0.5（-1.1）
        "audio/voice/v_shen_a307_firsteat.mp3": 0.4,       # -17.4 → -17.0；峰值 ≤ -0.5（-1.8）
        "audio/voice/v_xu_a104_autumn.mp3": 0.3,           # -19.1 → -18.8；峰值 ≤ -0.5（-0.5）
        "audio/voice/v_xu_a204_archives.mp3": 2.2,         # -19.2 → -17.0；峰值 ≤ -0.5（-1.7）
}

    def lw_mix_volume(path):
        """按混音表返回 linear relative_volume（未登记的文件按 1.0，不动）。"""
        return 10 ** (LW_AUDIO_MIX_DB.get(path, 0.0) / 20.0)

    def lw_draft_audio_enabled():
        """设置项 SET-21：音乐/环境/音效草稿是否允许播放（默认开；可在设置里关闭）。"""
        return bool(getattr(persistent, "lw_draft_audio", True))

    def lw_draft_voice_enabled():
        """设置项 SET-22：角色语音草稿是否允许播放（默认开；可在设置里关闭）。"""
        return bool(getattr(persistent, "lw_draft_voice", True))

    def lw_set_maintenance_layer(maintenance):
        """按 mechanism-spec 的缓变规则调整 L2 旋律层；设置改动只发生在场景切换处。
        当前 bgm_l2 上挂的是单轨 BGM 草稿，缓降作用于整轨（占位近似，后续打磨分轨替换，D-060）。"""
        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            return
        target = 0.5 if maintenance >= 4 else 1.0
        renpy.music.set_volume(target, delay=5.0, channel="bgm_l2")

    def lw_stop_draft_audio(fadeout=0.0):
        """停止全部草稿音乐/环境层（不影响语音与系统音效通道；D-082 含 amb2 叠层通道）。"""
        for ch in ("bgm_l1", "bgm_l2", "bgm_l3", "amb", "amb2"):
            try:
                renpy.music.stop(channel=ch, fadeout=fadeout)
            except Exception:
                pass
        try:
            store.lw_current_bgm_key = ""
            store.lw_current_amb_key = ""
            store.lw_current_amb2_key = ""
        except Exception:
            pass

    def lw_apply_amb_overlay(spec):
        """D-082：第二层环境叠加（amb2 通道，低音量复用现有循环）。
        spec 为 (环境键, 线性系数) 或 None（停叠层）。同一环境键不重复起播。"""
        if not spec:
            if renpy.music.get_playing(channel="amb2"):
                renpy.music.stop(channel="amb2", fadeout=0.8)
            try:
                store.lw_current_amb2_key = ""
            except Exception:
                pass
            return
        amb_key, gain = spec
        if store.lw_current_amb2_key == amb_key:
            return
        path = LW_AUDIO_DRAFT_FILES.get(amb_key)
        if not path:
            return
        renpy.music.play(path, channel="amb2", loop=True, fadein=1.5,
                         relative_volume=lw_mix_volume(path) * gain)
        store.lw_current_amb2_key = amb_key

    def lw_stop_voice(fadeout=0.0):
        """停止当前角色语音（换场景或关闭语音时调用）。"""
        try:
            renpy.music.stop(channel="voice_ai", fadeout=fadeout)
        except Exception:
            pass

    def lw_sync_scene_audio(scene_key):
        """场景切换时同步草稿音频：按场景切 BGM-A / BGM-B，按场景切环境循环；换场景时停掉上一条语音。
        若设置里关闭了草稿音频，则停掉全部草稿音乐/环境声音。全程无声音也可正常阅读。"""
        lw_stop_voice(fadeout=0.0)

        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            lw_stop_draft_audio(fadeout=0.0)
            return

        bgm_key = LW_AUDIO_BGM_SCENES.get(scene_key, "bgm_dike_a")
        if bgm_key == "bgm_night_low":
            # BGM-C 双分层：L1 环境铺底 + L2 稀疏旋律（maintenance>=4 时 L2 缓降，见 lw_set_maintenance_layer）
            if (store.lw_current_bgm_key != bgm_key
                    or not renpy.music.get_playing(channel="bgm_l1")
                    or not renpy.music.get_playing(channel="bgm_l2")):
                renpy.music.stop(channel="bgm_l2", fadeout=0.0)
                renpy.music.play(LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"], channel="bgm_l1", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES["bgm_night_low_l1"]))
                renpy.music.play(LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"], channel="bgm_l2", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES["bgm_night_low_l2"]))
                store.lw_current_bgm_key = bgm_key
        else:
            if store.lw_current_bgm_key != bgm_key or not renpy.music.get_playing(channel="bgm_l2"):
                if renpy.music.get_playing(channel="bgm_l1"):
                    renpy.music.stop(channel="bgm_l1", fadeout=0.0)
                renpy.music.play(LW_AUDIO_DRAFT_FILES[bgm_key], channel="bgm_l2", loop=True, fadein=2.0,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[bgm_key]))
                store.lw_current_bgm_key = bgm_key

        # 维持成本缓变（读取当前叙事状态，仅场景切换处更新）
        lw_set_maintenance_layer(getattr(store, "inkv_maintenance", 2))

        amb_key = LW_AUDIO_AMBIENCE_SCENES.get(scene_key, "")
        if store.lw_current_amb_key != amb_key:
            if amb_key:
                renpy.music.play(LW_AUDIO_DRAFT_FILES[amb_key], channel="amb", loop=True, fadein=1.5,
                                 relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[amb_key]))
            else:
                renpy.music.stop(channel="amb", fadeout=0.0)
            store.lw_current_amb_key = amb_key

        # D-082：换场景时重算第二层环境叠底（场景级；label 级在 lw_audio_on_label 里再更新）
        lw_apply_amb_overlay(LW_AUDIO_OVERLAY_SCENES.get(scene_key))

    def lw_stop_all_audio():
        """「我现在需要离开」/试读结束：立即淡出全部剧情声音（含草稿音频与语音）。"""
        for ch in ("music", "bgm_l1", "bgm_l2", "bgm_l3", "amb", "amb2", "sfx_daily", "voice_ai", "sound"):
            try:
                renpy.music.stop(channel=ch, fadeout=0.4)
            except Exception:
                pass

    def lw_play_voice(cue):
        """播放一条角色语音草稿（独立开关 SET-22，不依赖 SET-21）；字幕仍以正文为准。"""
        if not cue or not lw_draft_voice_enabled():
            return
        try:
            if renpy.loadable(cue):
                renpy.music.stop(channel="voice_ai", fadeout=0.0)
                renpy.music.play(cue, channel="voice_ai", loop=False,
                                 relative_volume=lw_mix_volume(cue))
        except Exception:
            pass

    def lw_voice_on_text(what):
        """按台词原文触发语音（character_callback 的 begin 事件调用；用于台词不在 knot 首句的情形）。"""
        cue = LW_VOICE_TEXT_CUES.get(what or "")
        if cue:
            lw_play_voice(cue)

    def lw_voice_text_callback(event, interact=True, **kwargs):
        if event == "begin":
            try:
                lw_voice_on_text(kwargs.get("what", ""))
            except Exception:
                pass

    def lw_audio_on_label(label_name, *args):
        """场景内中途起雨 / 短音效 / 角色语音草稿（由 label_callback 调用，D-066 / D-069）。"""
        # 语音：独立开关，不依赖 SET-21
        lw_play_voice(LW_VOICE_CUES.get(label_name))

        if not LW_AUDIO_DRAFT_AVAILABLE or not lw_draft_audio_enabled():
            lw_apply_amb_overlay(None)
            return

        if label_name in LW_AUDIO_RAIN_LABELS:
            rain_file = LW_AUDIO_DRAFT_FILES["amb_rain"]
            if renpy.music.get_playing(channel="amb") != rain_file:
                renpy.music.play(rain_file, channel="amb", loop=True, fadein=1.5,
                                 relative_volume=lw_mix_volume(rain_file))
                store.lw_current_amb_key = "amb_rain"

        amb_label_key = LW_AUDIO_AMBIENCE_LABELS.get(label_name)
        if amb_label_key and store.lw_current_amb_key != amb_label_key:
            renpy.music.play(LW_AUDIO_DRAFT_FILES[amb_label_key], channel="amb", loop=True, fadein=1.5,
                             relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[amb_label_key]))
            store.lw_current_amb_key = amb_label_key

        # D-082：label 级叠层优先；若该 label 切换了环境但没有叠层声明，则回落到场景级叠层
        if label_name in LW_AUDIO_OVERLAY_LABELS:
            lw_apply_amb_overlay(LW_AUDIO_OVERLAY_LABELS[label_name])
        elif label_name in LW_AUDIO_AMBIENCE_LABELS:
            lw_apply_amb_overlay(LW_AUDIO_OVERLAY_SCENES.get(store.lw_current_visual_scene))

        sfx_key = LW_AUDIO_SFX_LABELS.get(label_name)
        if sfx_key:
            try:
                if renpy.loadable(LW_AUDIO_DRAFT_FILES[sfx_key]):
                    renpy.music.play(LW_AUDIO_DRAFT_FILES[sfx_key], channel="sfx_daily", loop=False,
                                     relative_volume=lw_mix_volume(LW_AUDIO_DRAFT_FILES[sfx_key]))
            except Exception:
                pass

    def lw_audio_label_callback(label, abnormal=False):
        try:
            lw_audio_on_label(label)
        except Exception:
            pass

init 999 python:
    if lw_audio_label_callback not in config.label_callbacks:
        config.label_callbacks.append(lw_audio_label_callback)
    if lw_voice_text_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(lw_voice_text_callback)

default lw_current_bgm_key = ""
default lw_current_amb_key = ""
default lw_current_amb2_key = ""