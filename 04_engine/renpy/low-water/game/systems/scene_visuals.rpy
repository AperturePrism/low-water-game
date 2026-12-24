# 《低水位》场景画面（D-056 Phase B AI 生成临时美术 + D-066 全素材接入 + D-068 4-03 沈青立绘扩用 + D-069 素材扩充包与 4-04 + D-071 4-05 + D-072 4-06～4-08 + D-080 全场景背景补齐 15 张 + D-081 立绘变体/老吴/9 段静帧微动 + D-082 老吴温和/逐句表情 cue + D-083 老吴严肃/疲惫/逐句表情 cue 扩到 86 条 + D-088 6 张专属背景 + 3 张新立绘表情 + D-089 6 张专属背景 + 2 张新立绘表情 + D-099 5 张专属背景回补高频复用组）
#
# —— D-099（2026-12-22）素材打磨第十九轮（AI 生成 · demo 临时资产）——
#   专属背景 +5（各配一段 ffmpeg zoompan 微动循环 WebM，按 D-097 复用审计补最严重的 5 组默认背景）：
#     images/bg/bg_04g_room_night_table.png      洪闸巷 5 号楼单间·六月初夜·床头墙贴方格表（1-03 / 2-01）
#     images/bg/bg_04h_room_night_summer.png     洪闸巷 5 号楼单间·七月末夏夜·开窗台扇凉席（2-09 初始 / w_none）
#     images/bg/bg_04i_room_morning_july.png     洪闸巷 5 号楼单间·七月中旬上午亮窗（2-08）
#     images/bg/bg_01f_dike_morning_receded.png  安澜堤·八月末退水清晨·水尺泥线/收警戒线（3-06 dike）
#     images/bg/bg_08l_tailor_afternoon_july.png 秀兰裁缝铺·七月上旬午后·深蓝布料粉笔灰线（2-06）
#   逐句表情 cue +12（LW_VISUAL_TEXT_CUES 288 → 300：show 289 / hide 2 / bg 9）；语音 +6（120 → 126）。
#   只切表情/背景，不改文本、变量、门槛与结局。
#
#
# —— D-096（2026-12-22）素材打磨第十六轮（AI 生成 · demo 临时资产）——
#   不新增 PNG / WebM、不改 ink 文本；重点台词表情 cue +17（LW_VISUAL_TEXT_CUES 247 → 264：show 253 / hide 2 / bg 9）：
#     1-06 姐姐「你只要做到这些，肯定就缓过来了」→ shenqing firm、「姐信你」→ shenqing smile；
#     2-02 林秀兰「中午吃了没？」→ linxiulan soft；
#     3-07 沈青「是不是想着，只要姐看了高兴，就能消停一点？」→ shenqing hurt、「你怕姐失望……」→ shenqing tired；
#     4-02 许野约定「……别的都不问」→ xuye firm、「那今天不算」→ xuye smile；
#     4-03 沈青「不贴了？」→ shenqing worried、「……成。姐等你消息……」→ shenqing warm；
#     4-04 林秀兰「铺子我盘给隔壁了，月底交钥匙」→ linxiulan calm、「……给你留三个月」→ linxiulan soft；
#     4-05 沈青「站一会儿……你放心，不上楼」→ shenqing warm、许野「重新给你拿一双」→ xuye soft；
#     4-07 E-A1/E0-A 沈青「我买了菜……」→ shenqing worried、E-A2「按表来总是有用的」→ shenqing smile、
#          E-B1「我又不是什么重要的人……」→ xuye tired、E-C2「这把锁起雾天爱卡……」→ linxiulan calm。
# —— D-095（2026-12-22）素材打磨第十五轮（AI 生成 · demo 临时资产）——
#   不新增 PNG / WebM、不改 ink 文本；清理 3 个未引用遗留 image 定义（bg_library_sorting / bg_sister_home / bg_tailor_open；
#   对应 3 PNG + 3 WebM 外置归档至 ~/LowWaterAssets/retired/asset-pack-d095/，背景定义 51 → 48、WebM 51 → 48）；
#   重点台词 / 换景 cue +6（LW_VISUAL_TEXT_CUES 241 → 247：show 236 / hide 2 / bg 9）：
#     1-01 「来了。」→ laowu soft；1-08 回巷 → bg_alley_night、上楼 → bg_room_night；
#     4-06 巷口炒粉摊 → bg_alley_stall_night、进门 → bg_room_night；4-08 走进亮灯的街 → bg_alley_night。
#
# —— D-094（2026-12-22）素材打磨第十四轮（AI 生成 · demo 临时资产）——
#   本轮不改 ink 文本，只补接入缺口（复用既有 24 张立绘 / 50 张背景，无新增 PNG）：
#     1-07 退水滩涂：新增 label 块（scene_start 显示 xuye calm → scene_end 隐藏）+ 5 条逐句表情 cue；
#     2-03 梅雨：4 条文字换景 cue（单间阴天 → 图书馆阅览室 → 堤下街梅雨 → 单间夜）+ 老吴 2 条表情 cue + 1 条 hide；
#     2-04 外号：许野在门槛上就已出场，前段补 7 条表情 cue（smile 5 / worried 1 / calm 1）+ 1 条 hide；
#     3-06 水退了：新增 label 块（单间八月 → 早市 → 堤上晨景 → 白滩涂 → 回早市）；
#     LW_VISUAL_TEXT_CUES 221 → 241 条（show 235 / hide 2 / bg 4）；lw_visual_on_text 新增 bg 动作。
#
# —— D-093（2026-12-22）素材打磨第十三轮（AI 生成 · demo 临时资产）——
#   立绘 +2（900×1350 透明底，与既有立绘同滤镜调色；四角色表情齐平各 6 张，D-093 起立绘共 24 张）：
#     images/chars/ch_linxiulan_worried.png  林秀兰·担忧（4-04 问「你要不要接」/ 门口叮嘱「路上下雨就躲一躲」）
#     images/chars/ch_xuye_firm.png          许野·坚定（4-02「最低限度的」「证明一下今天这人还在」）
#   逐句表情 cue 新增 10 条（LW_VISUAL_TEXT_CUES 211 → 221 条）：
#     林秀兰 worried 2（4-04 ×2，新增表情）、林秀兰 soft 2（4-04 / 3-09）、林秀兰 calm 1（4-04）、林秀兰 stern 1（4-04）、
#     许野 firm 2（4-02 ×2，新增表情）、许野 soft 1（4-02）、许野 worried 1（4-02）；
#     只切表情，不改文本、变量、门槛与结局。
#
# —— D-092（2026-12-22）素材打磨第十二轮（AI 生成 · demo 临时资产）——
#   专属背景 +6（各配一段 ffmpeg zoompan 微动循环 WebM，打散 4-07 七结局 / 4-02 / 3-01 / 3-02 / 3-08 的旧背景复用）：
#     images/bg/bg_02c_library_rain.png      图书馆二楼旧书整理室·涨水暴雨天（3-01 moving_books / books_with_xuye；3-02 call2 / call2_after）
#     images/bg/bg_04f_room_overcast.png     洪闸巷 5 号楼单间·白天阴天（4-07 e_a1 / e_a2 / e0_a）
#     images/bg/bg_05f_alley_stall_night.png 洪闸巷口·秋夜炒粉摊（4-02 b_stall；4-07 e_b1 / e0_b）
#     images/bg/bg_08j_tailor_dryclean.png   秀兰裁缝铺门口·十月底阴天·干洗店新招牌（4-07 e_c2）
#     images/bg/bg_08k_tailor_halfempty.png  秀兰裁缝铺内·搬空后的半张工作台（4-07 e_c1 / e0_c）
#     images/bg/bg_11i_dike_steps_night.png  安澜堤·八月下旬夜·水尺旁石阶（3-08 初始背景）
#   立绘 +2（900×1350 透明底，与既有立绘同滤镜调色；D-092 起立绘共 22 张）：
#     images/chars/ch_laowu_worried.png      老吴·担忧
#     images/chars/ch_shenqing_hurt.png      沈青·眼圈发红忍着
#   逐句表情 cue 新增 11 条 + 既有 1 条改指新表情（LW_VISUAL_TEXT_CUES 200 → 211 条）：
#     老吴 worried 2（2-03 / 3-01）、沈青 hurt 2（3-07 新增 / 2-08 改指）、沈青 firm 1（4-05）、沈青 warm 2（4-05 / 4-03）、
#     许野 soft 3（4-05 / 4-07 / 3-03）、林秀兰 soft 1（3-04）；只切表情，不改文本、变量、门槛与结局。
#
# —— D-089（2026-12-21）素材打磨第九轮（AI 生成 · demo 临时资产）——
#   专属背景 +6（各配一段 ffmpeg zoompan 微动循环 WebM，打散旧背景复用）：
#     images/bg/bg_08f_tailor_morning.png    秀兰裁缝铺·上午（1-05）
#     images/bg/bg_09c_sister_sunday.png     姐姐家客厅·周日饭桌（1-06）
#     images/bg/bg_09d_sister_feast.png      姐姐家客厅·七月初家宴（2-05）
#     images/bg/bg_05e_courtyard_night.png   洪闸巷 7 号楼门口天井·凌晨（2-07）
#     images/bg/bg_04d_room_august.png       洪闸巷 5 号楼单间·八月白天（3-09）
#     images/bg/bg_11g_dike_october.png      安澜堤·十月初水尺与桂花树（4-06）
#   立绘 +2（900×1350 透明底，与既有立绘同滤镜调色；D-089 起立绘共 18 张）：
#     images/chars/ch_shenqing_smile.png     沈青·真心的笑
#     images/chars/ch_laowu_smile.png        老吴·乐了笑开
#   逐句表情 cue 新增 10 条 + 既有 1 条改指新表情（LW_VISUAL_TEXT_CUES 162 → 172 条）：
#     老吴 smile 1（3-01“这个你也惦记着”改指）+ 1（3-01“管你两顿”）、沈青 smile 3（1-06 / 2-05 / 4-03）、
#     沈青 worried 2（1-06）、沈青 warm 1（4-07 e_a1）、许野 tired 1（4-07 e_b2）、林秀兰 calm / stern 2（4-07 e_c1）；
#     只切表情，不改文本、变量、门槛与结局。
#
# —— D-088（2026-12-21）素材打磨第八轮（AI 生成 · demo 临时资产）——
#   专属背景 +6（各配一段 ffmpeg zoompan 微动循环 WebM，减少旧背景复用）：
#     images/bg/bg_12_lane_market.png        堤下街·早市（1-01 walk_lane）
#     images/bg/bg_13_mudflat_dusk.png       澜江滩涂·六月初傍晚（1-07 全场景）
#     images/bg/bg_08e_tailor_afternoon.png  秀兰裁缝铺·午后（2-02 / 2-06）
#     images/bg/bg_09b_sister_home_noon.png  姐姐家客厅·八月近午（3-07）
#     images/bg/bg_04c_room_autumn.png       洪闸巷 5 号楼单间·九月初秋上午（4-03）
#     images/bg/bg_11f_dike_evening.png      安澜堤·秋日傍晚片尾（4-08）
#   立绘 +3（900×1350 透明底，与既有立绘同滤镜调色；D-088 起立绘共 16 张）：
#     images/chars/ch_shenqing_tired.png     沈青·疲惫仍撑着
#     images/chars/ch_xuye_smile.png         许野·笑开露虎牙
#     images/chars/ch_linxiulan_smile.png    林秀兰·眼角笑纹淡笑
#   逐句表情 cue 新增 9 条 + 既有 3 条改指新表情（LW_VISUAL_TEXT_CUES 153 → 162 条）：
#     许野 smile 6（1-04 虎牙笑改指 / 2-07 乐了 / 3-03 虎牙笑 + time_slip 回疲惫 / 3-05 修车 / 4-02 家当 / 4-05 蛋得趁热吃）、
#     林秀兰 smile 2（2-06“好什么好”改指 / 4-04 n 线“自己先笑了一下”）、
#     沈青 tired 3（3-07“你早说啊” / 3-07“笑了一声，很短” / 4-03“姐这周也累”改指）；
#     只切表情，不改文本、变量、门槛与结局。
#
# —— D-087（2026-12-21）素材打磨第七轮（AI 生成 · demo 临时资产）——
#   逐句表情 cue 新增 14 条（LW_VISUAL_TEXT_CUES 139 → 153 条：老吴 3 / 林秀兰 2 / 许野 9）：
#   补 3-01（老吴到馆/递伞、林秀兰中午、许野三轮车/搬书/b_honest）/ 3-02（老吴 c2_explain）/ 3-05（巷口/堤上/收尾 5 条）/
#   3-08（许野、林秀兰坐下各 1 条）；3-06 / 4-06 / 4-08 无立绘节点，不做 cue。只切表情，不改文本、变量、门槛与结局。
#
# —— D-086（2026-12-21）素材打磨第六轮（AI 生成 · demo 临时资产）——
#   逐句表情 cue 新增 12 条（LW_VISUAL_TEXT_CUES 127 → 139 条：老吴 2 / 许野 4 / 林秀兰 6）：
#   补 1-02（老吴收尾两句温和）/ 1-04（许野虎牙笑、递炒粉、蹲回去收工具）/ 1-05（审视 → 温和 → 转回机子）/
#   2-02（相熟后的三句温和与 c1 两支）/ 2-04（堤上「回去了」转平静）；
#   只切表情，不改文本、变量、门槛与结局。
#
# —— D-083（2026-12-21）素材打磨第三轮（AI 生成 · demo 临时资产）——
#   立绘新增 2 张：images/chars/ch_laowu_stern.png 老吴·严肃 / images/chars/ch_laowu_tired.png 老吴·疲惫
#   （900×1350 透明底，与既有立绘同滤镜调色；D-082 起立绘共 13 张）
#   逐句表情 cue 新增 58 条（LW_VISUAL_TEXT_CUES 28 → 86 条：老吴 6 / 林秀兰 22 / 沈青 13 / 许野 17）；
#   只切表情，不改文本、变量、门槛与结局。
#
# —— D-082（2026-12-21）素材打磨第二轮（AI 生成 · demo 临时资产）——
#   立绘新增 1 张：images/chars/ch_laowu_soft.png 老吴·温和（900×1350 透明底，与既有立绘同滤镜调色）
#   逐句表情 cue：在既有「进入场景 / 切换地点」的节点立绘之上，按台词原文在句间切换表情
#   （LW_VISUAL_TEXT_CUES，老吴 3 / 林秀兰 14 / 沈青 2 / 许野 5）；只切表情，不改文本、变量、门槛与结局。
#
# —— D-081（2026-12-20）素材缺口二次补齐（AI 生成 · demo 临时资产）——
#   立绘新增 6 张（900×1350 透明底，与既有立绘同滤镜调色）：
#     images/chars/ch_linxiulan_soft.png   林秀兰·温和（3-04 开门 / 4-04 c_take / 4-07 E-C1 / E-0 C 尾）
#     images/chars/ch_linxiulan_stern.png  林秀兰·审视（4-04 offer 盘店那段）
#     images/chars/ch_shenqing_firm.png    沈青·认真克制（4-03 c_deflect）
#     images/chars/ch_xuye_soft.png        许野·安静认真（4-07 E-B1 / E-0 B 尾）
#     images/chars/ch_xuye_tired.png       许野·疲惫（3-03 四天 / 4-02 b_msg / 4-07 E-B2）
#     images/chars/ch_laowu_calm.png       老吴·馆长（1-02 / 3-01 / 3-02）
#   静帧补微动：以下 9 张原静态背景改为 Movie 微动循环（video/*_loop.webm，5.0 s / 1280×720 / 24fps / VP9 静音）：
#     bg_room_night / bg_sister_home / bg_tailor_open / bg_library_sorting / bg_alley_dusk /
#     bg_door7_night / bg_street_flood / bg_tailor_outside / bg_mudflat_day
#   立绘接入：按场景节点（lw_visual_on_label）或按台词原文（LW_VISUAL_TEXT_CUES，1-04 许野出场 / 3-08 堤上那人）；
#   群像与过场角色（赵磊 / 苗苗 / 陈桂芳 / 二姨 / 初中生 / 老陈 / 猫「六点」）不做立绘，留在文字里。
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
# —— D-080（2026-12-20）全场景背景补齐：16 个「bg paper 纯暗底」场景 + 1-03 示例场景全部接上 AI 临时背景 ——
#   images/bg/bg_02_library_reading.png   图书馆老馆一楼借阅室·白天（+ video/bg02_library_reading_loop.webm）
#   images/bg/bg_03_library_sorting.png   图书馆二楼旧书整理室·白天
#   images/bg/bg_02b_library_flood.png    图书馆老馆门口·八月涨水沙袋（+ video/bg02b_library_flood_loop.webm）
#   images/bg/bg_05c_alley_dusk.png       洪闸巷口·五月傍晚
#   images/bg/bg_05d_alley_autumn.png     洪闸巷口·九月末桂花落满地（+ video/bg05d_alley_autumn_loop.webm）
#   images/bg/bg_04b_room_morning.png     洪闸巷 5 号楼 3 楼单间·上午（+ video/bg04_room_morning_loop.webm）
#   images/bg/bg_06_door7_night.png       洪闸巷 7 号楼门口·夏夜
#   images/bg/bg_06b_xuye_room.png        洪闸巷 7 号楼 1 楼许野出租屋·雨天（+ video/bg06b_xuye_room_loop.webm）
#   images/bg/bg_01e_dike_night.png       安澜堤·夜（+ video/bg01_dike_night_loop.webm）
#   images/bg/bg_07c_street_day.png       堤下街·秋初上午（+ video/bg07c_street_day_loop.webm）
#   images/bg/bg_07d_street_flood.png     堤下街·八月涨水积水
#   images/bg/bg_08d_tailor_outside.png   秀兰裁缝铺门口·白天（卷帘门半拉）
#   images/bg/bg_11b_mudflat_night.png    堤下滩涂·夏夜月亮（+ video/bg11b_mudflat_night_loop.webm）
#   images/bg/bg_11c_dike_summer_evening.png 安澜堤·七月夏暮（+ video/bg11c_dike_summer_evening_loop.webm）
#   images/bg/bg_11e_mudflat_day.png      澜江滩涂·七月退水后（2-09 w_b）
#   gui/window_icon.png / icon.icns / icon.ico  《低水位》应用图标（D-080：深青黑底 + 红白水尺 + 低位水线）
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
image bg_room_night = Movie(play="video/bg04_room_night_loop.webm", loop=True)
image bg_alley_night = Movie(play="video/bg05_alley_night_loop.webm", loop=True)
image bg_street_rain = Movie(play="video/bg07_street_rain_loop.webm", loop=True)
image bg_tailor_closed = Movie(play="video/bg08_tailor_closed_loop.webm", loop=True)
image bg_tailor_workbench = Movie(play="video/bg08_workbench_loop.webm", loop=True)
image bg_gauge_morning = Movie(play="video/bg01_gauge_morning_loop.webm", loop=True)
image bg_bus_stop_rain = Movie(play="video/bg10_bus_stop_rain_loop.webm", loop=True)
image bg_dike_autumn = Movie(play="video/bg11_dike_autumn_loop.webm", loop=True)
# —— D-080 新增 15 张背景（D-081 起 15/15 全部为微动循环）——
image bg_library_reading = Movie(play="video/bg02_library_reading_loop.webm", loop=True)
image bg_library_flood = Movie(play="video/bg02b_library_flood_loop.webm", loop=True)
image bg_alley_dusk = Movie(play="video/bg05c_alley_dusk_loop.webm", loop=True)
image bg_alley_autumn = Movie(play="video/bg05d_alley_autumn_loop.webm", loop=True)
image bg_room_morning = Movie(play="video/bg04_room_morning_loop.webm", loop=True)
image bg_door7_night = Movie(play="video/bg06_door7_night_loop.webm", loop=True)
image bg_xuye_room = Movie(play="video/bg06b_xuye_room_loop.webm", loop=True)
image bg_dike_night = Movie(play="video/bg01_dike_night_loop.webm", loop=True)
image bg_street_day = Movie(play="video/bg07c_street_day_loop.webm", loop=True)
image bg_street_flood = Movie(play="video/bg07d_street_flood_loop.webm", loop=True)
image bg_tailor_outside = Movie(play="video/bg08d_tailor_outside_loop.webm", loop=True)
image bg_mudflat_night = Movie(play="video/bg11b_mudflat_night_loop.webm", loop=True)
image bg_dike_summer_evening = Movie(play="video/bg11c_dike_summer_evening_loop.webm", loop=True)
image bg_mudflat_day = Movie(play="video/bg11e_mudflat_day_loop.webm", loop=True)
# —— D-088 新增 6 张专属背景（各配 ffmpeg zoompan 微动循环）——
image bg_lane_market = Movie(play="video/bg12_lane_market_loop.webm", loop=True)
image bg_mudflat_dusk = Movie(play="video/bg13_mudflat_dusk_loop.webm", loop=True)
image bg_tailor_afternoon = Movie(play="video/bg08e_tailor_afternoon_loop.webm", loop=True)
image bg_sister_home_noon = Movie(play="video/bg09b_sister_home_noon_loop.webm", loop=True)
image bg_room_autumn = Movie(play="video/bg04c_room_autumn_loop.webm", loop=True)
image bg_dike_evening = Movie(play="video/bg11f_dike_evening_loop.webm", loop=True)
# —— D-089 新增 6 张专属背景（各配 ffmpeg zoompan 微动循环）——
image bg_tailor_morning = Movie(play="video/bg08f_tailor_morning_loop.webm", loop=True)
image bg_sister_sunday = Movie(play="video/bg09c_sister_sunday_loop.webm", loop=True)
image bg_sister_feast = Movie(play="video/bg09d_sister_feast_loop.webm", loop=True)
image bg_courtyard_night = Movie(play="video/bg05e_courtyard_night_loop.webm", loop=True)
image bg_room_august = Movie(play="video/bg04d_room_august_loop.webm", loop=True)
image bg_dike_october = Movie(play="video/bg11g_dike_october_loop.webm", loop=True)
# —— D-090 新增 6 张专属背景（各配 ffmpeg zoompan 微动循环）——
image bg_tailor_closed_autumn = Movie(play="video/bg08g_tailor_closed_autumn_loop.webm", loop=True)
image bg_tailor_halfopen = Movie(play="video/bg08h_tailor_halfopen_loop.webm", loop=True)
image bg_tailor_summer = Movie(play="video/bg08i_tailor_summer_loop.webm", loop=True)
image bg_sister_home_summer = Movie(play="video/bg09e_sister_home_summer_loop.webm", loop=True)
image bg_dike_late_autumn = Movie(play="video/bg11h_dike_late_autumn_loop.webm", loop=True)
image bg_room_winter = Movie(play="video/bg04e_room_winter_loop.webm", loop=True)
# —— 立绘（D-083 起 13 张：4 张既有 + 6 张 D-081 变体 / 老吴 + 1 张老吴温和 + 2 张老吴严肃/疲惫；D-088 起 16 张）——
image shenqing warm = "images/chars/shenqing_warm.png"
image shenqing worried = "images/chars/shenqing_worried.png"
image shenqing firm = "images/chars/ch_shenqing_firm.png"
image linxiulan calm = "images/chars/ch_linxiulan_calm.png"
image linxiulan soft = "images/chars/ch_linxiulan_soft.png"
image linxiulan stern = "images/chars/ch_linxiulan_stern.png"
image xuye calm = "images/chars/ch_xuye_calm.png"
image xuye soft = "images/chars/ch_xuye_soft.png"
image xuye tired = "images/chars/ch_xuye_tired.png"
image laowu calm = "images/chars/ch_laowu_calm.png"
image laowu soft = "images/chars/ch_laowu_soft.png"
image laowu stern = "images/chars/ch_laowu_stern.png"
image laowu tired = "images/chars/ch_laowu_tired.png"
# —— D-088 新增 3 张表情变体（16 张）——
image shenqing tired = "images/chars/ch_shenqing_tired.png"
image xuye smile = "images/chars/ch_xuye_smile.png"
image linxiulan smile = "images/chars/ch_linxiulan_smile.png"
# —— D-089 新增 2 张表情变体（18 张）——
image shenqing smile = "images/chars/ch_shenqing_smile.png"
image laowu smile = "images/chars/ch_laowu_smile.png"
# —— D-091 新增 2 张表情变体（20 张）——
image linxiulan tired = "images/chars/ch_linxiulan_tired.png"
image xuye worried = "images/chars/ch_xuye_worried.png"
# —— D-092 新增 6 张专属背景（各配 ffmpeg zoompan 微动循环，打散旧背景复用）——
image bg_library_rain = Movie(play="video/bg02c_library_rain_loop.webm", loop=True)
image bg_room_overcast = Movie(play="video/bg04f_room_overcast_loop.webm", loop=True)
image bg_alley_stall_night = Movie(play="video/bg05f_alley_stall_night_loop.webm", loop=True)
image bg_tailor_dryclean = Movie(play="video/bg08j_tailor_dryclean_loop.webm", loop=True)
image bg_tailor_halfempty = Movie(play="video/bg08k_tailor_halfempty_loop.webm", loop=True)
image bg_dike_steps_night = Movie(play="video/bg11i_dike_steps_night_loop.webm", loop=True)
# —— D-092 新增 2 张表情变体（22 张）——
image laowu worried = "images/chars/ch_laowu_worried.png"
image shenqing hurt = "images/chars/ch_shenqing_hurt.png"
# —— D-093 新增 2 张表情变体（24 张）——
image linxiulan worried = "images/chars/ch_linxiulan_worried.png"
image xuye firm = "images/chars/ch_xuye_firm.png"
# D-097：3 个新表情变体
image shenqing stern = "images/chars/ch_shenqing_stern.png"
image xuye hurt = "images/chars/ch_xuye_hurt.png"
image linxiulan firm = "images/chars/ch_linxiulan_firm.png"
# D-098：老吴第 7 张表情变体（沉稳笃定）
image laowu firm = "images/chars/ch_laowu_firm.png"
# —— D-099 新增 5 张专属背景（各配 ffmpeg zoompan 微动循环；D-097 复用审计补景）——
image bg_room_night_table = Movie(play="video/bg04g_room_night_table_loop.webm", loop=True)
image bg_room_night_summer = Movie(play="video/bg04h_room_night_summer_loop.webm", loop=True)
image bg_room_morning_july = Movie(play="video/bg04i_room_morning_july_loop.webm", loop=True)
image bg_dike_morning_receded = Movie(play="video/bg01f_dike_morning_receded_loop.webm", loop=True)
image bg_tailor_afternoon_july = Movie(play="video/bg08l_tailor_afternoon_july_loop.webm", loop=True)

# 立绘位置：右侧，底部贴齐，缩放 0.52（900×1350 → 468×702；虚拟分辨率 1280×720）
transform lw_sprite_right:
    xalign 0.80
    yalign 1.0
    zoom 0.52

default lw_current_visual_scene = ""

# D-081：按台词原文触发立绘（挂在 config.all_character_callbacks 的 begin 事件，和语音文本触发同一机制）。
# 只用于角色在场景中途才出场、没有独立 label 可挂的少数节点。
define LW_VISUAL_TEXT_CUES = {
    # 1-04 巷口：许野自报家门时出场（此前是六点与工具；upstairs 换景会清掉立绘）
    "「我住 7 号楼，一楼。」他朝身后的门洞扬了扬下巴，「许野。言午许，野外的野。」": ("show", "xuye calm"),
    # 3-08 堤上：谁在你旁边坐下来，就显示谁；老陈与“没有人”分支不显示立绘
    "是姐姐。她没穿外套，只穿着一件薄毛衣，手里拎着个塑料袋，里面窸窸窣窣的。她坐下来以后，没有看你，只把袋口解开，从里头摸出一条薄外套，抖开，搭在你肩上。": ("show", "shenqing warm"),
    "是许野。他穿着那件洗得发白的工装外套，肩膀上还沾着一点机油印子，手里拎着两瓶水。他在你旁边坐下，把其中一瓶放在你脚边的石阶上，瓶盖已经拧松了。": ("show", "xuye calm"),
    "是林师傅。她走得很慢，手里拿着一只搪瓷缸，走到石阶边，先把手里的东西放下，才慢慢坐下来。": ("show", "linxiulan calm"),
    # —— D-082 逐句表情 cue（24 条；按角色分组，字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 老吴·温和
    "「你这两天脸色不大好。」老吴把饭盒盖扣上，「早饭吃了没有？」": ("show", "laowu soft"),
    "「哟。」老吴抬头看了一眼，笑了，「这个你也惦记着。」": ("show", "laowu smile"),
    "你下楼接过话筒。老吴没走，站在旁边擦他的搪瓷杯，擦了两下，低声说：「第三回了啊，今天。」他把杯子放下，又嘟囔了一句，「你脸色不好。楼上那点活儿，慢慢干。」": ("show", "laowu soft"),
    # 林秀兰（1-05 审视 → 温和 → 平静 → 温和；2-02 温和 → 平静；2-06 温和 → 平静；4-01 温和 → 平静；4-05 温和）
    "「剪歪了。」她翻起裤脚给你看，「这么长一截线，走的是斜的。你拿什么剪的？」": ("show", "linxiulan stern"),
    "「脸色跟布头似的。」她瞥了你一眼，「早饭吃了没有？没吃先去巷口买个包子，我不差你这两分钟。」": ("show", "linxiulan soft"),
    "「布料本来就不经折腾。」她拿起一只粉饼，在裤脚上比了比，「这样吧，我往里再收半公分，把歪的那道压进去。看不出来。」": ("show", "linxiulan calm"),
    "「下回别自己动剪子。衣裳不比别的，剪错了，接不回去。」": ("show", "linxiulan soft"),
    "「吃了。别浪费。」": ("show", "linxiulan soft"),
    "「你干了一下午活。」她把钱往你那边推了推，「干活就得给钱。别的我不管。」": ("show", "linxiulan calm"),
    "「脸怎么这么白。」她拿蒲扇朝你扇了两下，「又没睡？进去坐，别在日头底下站着。」": ("show", "linxiulan soft"),
    "「我三十多那会儿，也在屋里待过。」": ("show", "linxiulan soft"),
    "她低头看了看手里的蒲扇：「没什么好的。就那么过。衣裳破了就补。」": ("show", "linxiulan soft"),
    "「好什么好。」林秀兰笑了一声，眼角的皱纹挤在一起，「就那么过。」": ("show", "linxiulan smile"),
    "她转头看你，目光很平，不重也不轻。": ("show", "linxiulan calm"),
    "「先喝口水。刚烧的。」": ("show", "linxiulan soft"),
    "「开了四天了。」林秀兰把热水瓶搁回脚边，「那天歇够了，就把门拉起来了。头一天只开了半个上午。坐不住，腰跟断了似的。」": ("show", "linxiulan tired"),
    "「你不用好起来，我才能叫你。你不好，也可以来。」": ("show", "linxiulan soft"),
    # 沈青（4-03 c_yes_talk：说“想给你排个一二三”时担忧 → 说“已经不算少了”时转回温和）
    "「姐又想给你排个一二三了。」她说，嘴角扯了一下，笑得不太像笑，「早睡啊，按时吃饭啊，中午下楼走二十分钟啊。姐这一路过来，背了一肚子的话，刚才在门口一站，全忘了。」": ("show", "shenqing worried"),
    "「你这周还能下楼买盐，还能在巷子里站一会儿。」她说得很慢，「姐听着，觉得这已经不算少了。」": ("show", "shenqing warm"),
    # 许野（2-04 堤上夜谈 / 3-01 暂停脚步 / 3-05 巡堤 / 4-02 炒粉摊）
    "「你看，」他把声音放低，「是不是假的。」": ("show", "xuye soft"),
    "「前天晚上给你发了条消息。」他忽然开口，眼睛看着雨里的堤那头。": ("show", "xuye soft"),
    "「我还以为你回你姐那儿了。」他说这话的时候语气很平常，跟问今天吃了没一样。他拧开瓶盖，喝了一口，也没看你，「没催你。就是问一声。」": ("show", "xuye soft"),
    "「票买了。」他说，「硬座，二十六个钟头。到了昆明再转大巴，四个钟头。」": ("show", "xuye soft"),
    "许野看着那只瓶盖，笑了一声：「它说该我喝。」把自己那瓶也拿牙咬开了。": ("show", "xuye soft"),
    # —— D-083 逐句表情 cue（58 条；老吴 6 / 林秀兰 22 / 沈青 13 / 许野 17；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 老吴（1-02 疲惫 → 平静 → 疲惫；3-01 涨水 严肃 → 平静；3-02 占线 严肃）
    "「催什么。」老吴吹了吹杯口的枸杞，「书架还没刷漆呢。说是九月搬，我看悬。搬过去也好，那边窗户大。」": ("show", "laowu tired"),
    "吃完，老吴说：「下午有个小孩老来问那套《十万个为什么》，你帮着看看。」": ("show", "laowu calm"),
    "「嗯。」他把搪瓷杯里最后一口水喝完，「明天那批旧书还过不完？」": ("show", "laowu tired"),
    "「一楼靠地的，全搬。」老吴把蛇皮袋往沙袋堆上一压，拍了拍手上的沙，「合订本先搬，那些泡不起。别的书泡了还能晾，合订本泡了就是一堆纸浆。」": ("show", "laowu stern"),
    "十点多，二楼的旧书整理室已经码起了一排小山。合订本按年份，报纸按月份，斜着靠稳，压上镇纸。老吴上来瞧了一眼，数了数，说：「行。比我自己摆得齐。」": ("show", "laowu calm"),
    "老吴接起来，「喂」了一声，仰着头朝楼上喊：「小沈——电话！你姐！」": ("show", "laowu stern"),
    # 林秀兰（1-05 平静；2-02 温和 → 平静；2-06 平静 → 温和 → 平静；3-04 温和 → 平静；4-01 温和 → 平静 → 温和；4-04 / 4-05 / 4-07 c2）
    "「坐。」她朝门口的小板凳抬了抬下巴，「站着挡光。」": ("show", "linxiulan calm"),
    "她盯着你看了两秒：「脸都尖成这样了。你这脸，跟三天没吃饭似的。」": ("show", "linxiulan soft"),
    "「尽量就是不一定。」林秀兰把铁盒拿过去，顺手放在缝纫机旁边，「行吧。尽量。」": ("show", "linxiulan calm"),
    "「没忘就行。坐下分吧。黑的归黑的，白的归白的，剩下那些花里胡哨的放一格。」": ("show", "linxiulan calm"),
    "「一天就开两个钟头。有人来就接活，没人来，我就坐在这儿晒太阳。实在起不来，就在门口挂块木牌，写‘今日休息’。谁问起来，就说腰疼。」": ("show", "linxiulan soft"),
    "她说完，把蒲扇往你这边扇了扇：「你分你的。黑的归黑的。」": ("show", "linxiulan calm"),
    "「怕就对了。」她扯了扯嘴角，「我又不是铁打的。你也不是。」": ("show", "linxiulan soft"),
    "「我也有躺在床上起不来的时候。这三天牌挂着，你就当我也歇了三天。歇够了我自己会开门。不用你替我看门。」": ("show", "linxiulan calm"),
    "「你要是不想说话，就不说。坐着看外头也行。门口那点太阳，一会儿就晒到台阶上了。」": ("show", "linxiulan soft"),
    "「来，帮我个忙。」她把竹筐往你这边推了一下，「深色一格，浅色一格。拿不准的，先放边上那只小碗里。不着急，一颗一颗来。」": ("show", "linxiulan calm"),
    "「今天能待多久待多久。」她说得很随意，像在说炉子上还坐着一壶水，「分不完就搁这儿。明天还在。」": ("show", "linxiulan soft"),
    "「行了。」她站起身，拿手把竹筐往自己那边拖回一半，「剩下这点，我下午顺手就分了。你分得比我想的快。」": ("show", "linxiulan soft"),
    "「明天我还开。」她把缝纫机的针收好，盖上那块旧布，「你来不来都成。来了就分这一筐。」": ("show", "linxiulan calm"),
    "「盐在小卖部，拐角那家。今天摆出来了，就搁门口筐里。」她说，「下回路过，想进来就进来。不路过也没事。」": ("show", "linxiulan soft"),
    "「门我给你留着。走的时候别管它。」": ("show", "linxiulan soft"),
    "「别跟我说你会好好干。」她弯腰把纸箱往边上挪，「来就是了。」": ("show", "linxiulan soft"),
    "「不行就不行。这不丢人。」": ("show", "linxiulan soft"),
    "「铺子盘了，我正好歇歇。你也别把这事想得多大。」": ("show", "linxiulan tired"),
    "「你今天气色比上回好。慢慢来，手上有活干，心里就不慌。」": ("show", "linxiulan soft"),
    "「吃不完就剩着。别硬撑。」": ("show", "linxiulan soft"),
    "「明天来不来？」林秀兰把卷尺卷好，「来不了也没事。提前说一声，我把扣子给你留好。」": ("show", "linxiulan soft"),
    "「穿坏了拿回来换。」": ("show", "linxiulan soft"),
    # 沈青（1-06 担忧 ↔ 温和；2-05；3-07 担忧 ↔ 温和；4-03 c_yes_talk2）
    "「姐想了好几天。」她的声音低下来，拿手把碎发别到耳后，「你听姐说。不用一下子全做到。你按表来，一条一条打勾，别的都不用想。」": ("show", "shenqing worried"),
    "「这就对了！」她把纸又往你那边推了推，「姐就知道。你从小就这样，答应的事都能做到。」": ("show", "shenqing warm"),
    "「做不来？」她把纸拿回去，看了看上面的格子，又抬起头，「姐不是让你一天做到。做不来……做不来就少做两样。」": ("show", "shenqing worried"),
    "「姐不是非要你按这个来。」她过了一会儿才说，声音低下去，「姐就是……总得干点什么。」": ("show", "shenqing worried"),
    "「你嗯是啥意思？」她的声音还是温和的，只是快了半拍，「答应啦？你从小说嗯，姐就当你答应啊。」": ("show", "shenqing worried"),
    "「冰箱里那张表，姐回头贴一张。」她站在门口说，一手扶着门，「跟你包里那张一样的。姐也打勾。」": ("show", "shenqing warm"),
    "她拿起筷子，又放下。看了你一会儿，声音放低了：「那……先吃饭。今天不说这个。」": ("show", "shenqing worried"),
    "姐姐看着你，慢慢地、很郑重地点了点头：「行。吃完饭，姐听你说。」": ("show", "shenqing warm"),
    "「小禾，」她说，「你告诉姐，这上面哪几个勾是真的？」": ("show", "shenqing worried"),
    "「你先吃饭。」她说，「姐不问了。今天不问。」": ("show", "shenqing warm"),
    "「姐今天不让你补。」她说，「也不问你哪几格是真的。你不想说，就先不说。」": ("show", "shenqing warm"),
    "「行。先不贴。」她说得很干脆，说完又停了停，像在习惯这三个字，「姐拿回去，收抽屉里。哪天你想贴了，跟姐说。你不说，姐不贴。」": ("show", "shenqing warm"),
    "「那……下周六，姐还能来不？」她问得很小心，像在问一件自己也知道没把握的事，「姐不进门，就在门口站站。」": ("show", "shenqing worried"),
    # 许野（3-03 疲惫 → 认真；3-05 巡堤 认真 ↔ 疲惫；4-02 十点前 认真 → 平静 → 认真；4-05 B 支）
    "「哎。」他说，「这样也挺好的。谁也不用装。」": ("show", "xuye tired"),
    "「你怕的不是我这儿。」他说，「你是怕再待下去，窗帘就拉不开了。」": ("show", "xuye soft"),
    "「那就再说。」他抬起头，「到时候你想回来，就回来。想换个地方，就去换个地方。反正不会比眼下更差。」": ("show", "xuye soft"),
    "他顿了一下，自己先摇了摇头：「我知道不一样。换个地方，也不见得就好了。可我想不出别的办法。」": ("show", "xuye tired"),
    "「行。」他说，「上回你说不想再那样待下去的时候，我就想过，你不一定肯走。」": ("show", "xuye soft"),
    "「行。」他点了点头，像是把什么话咽了回去，「我还以为……算了。」": ("show", "xuye tired"),
    "「行。」他把手撑在膝盖上，站了起来，「你不用现在说。十月还早。」": ("show", "xuye soft"),
    "「我那个包，你看见了。」他忽然说。": ("show", "xuye soft"),
    "「之前还想着，走得越远越好。真到要走了，发现也没别的。就是换个地方修车，换个地方吃粉。」": ("show", "xuye soft"),
    "「就是跟你说一声。」他抬眼看你，「总不能到时候你路过，发现灯不亮了，还以为我怎么了。」": ("show", "xuye soft"),
    "「生什么气。我自己还经常忘了吃饭。」他拿筷子敲了一下盘子边，「本来就是最低限度的。能发就发，发不了就算。」": ("show", "xuye calm"),
    "「那什么。」他顿了顿，像是想说什么，末了只说，「回去路上慢点。巷口那盏路灯坏了几天了，黑。」": ("show", "xuye worried"),
    "「上去吧。」许野在 7 号楼门口说，「十点前，还早。」": ("show", "xuye soft"),
    "「跟你说一声。我十月初走。云南。这回真走了。」": ("show", "xuye soft"),
    "「灯我照旧开着。到月底。」他说，「你要是哪天路过，看见灯亮着，就是还没走。」": ("show", "xuye soft"),
    "「你姐那些话，你听不进去就不听。可你要是哪天自己的话也听不进去了，记得跟我说一声。我不劝你，我就陪你骂两句。」": ("show", "xuye soft"),
    "「我下个月可能真走了。」他说得很随意，像在说老王明天不进粉，「车票改签过一次，还能改。」": ("show", "xuye soft"),
    # —— D-085 逐句表情 cue（41 条；林秀兰 15 / 沈青 13 / 许野 13；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 林秀兰（D-085）
    "她把线板翻了个面，接着绕：「比划粉好。划粉一擦就没了，灰线在那儿，你什么时候看，它都在那儿。」": ("show", "linxiulan soft"),
    "她拿起蒲扇，在手里转了一下：「后来发现，待着也是待着，不如把店开着。」": ("show", "linxiulan soft"),
    "走到巷口，她在身后说了一句：「下回来，不用挑有活的时候。来坐也行。铺子里别的没有，板凳有。」": ("show", "linxiulan soft"),
    "「哟。小禾。」她把门从里头拉开一条缝，探出半个头来，头发没梳，「找我？」": ("show", "linxiulan soft"),
    "「别站着。进来喝口水。」": ("show", "linxiulan soft"),
    "看见你，她抬了抬下巴：「来了？站那儿干什么。」": ("show", "linxiulan calm"),
    "「牌子还是那块牌子。挂出去，是给外头的人看的。收回来，是给我自己看的。今天不挂了——不挂，也不代表以后用不着它。」": ("show", "linxiulan calm"),
    "「你上回分扣子，分得挺清楚。」她说，「这回也照那样。分错了也没人罚你。」": ("show", "linxiulan soft"),
    "「我十一点半收。」她说，「今天也就这样了。下午不开了。」": ("show", "linxiulan calm"),
    "「三天就三天。周一、周三、周五。上午九点来，下午四点走。来不了提前说一声，别让我把台子空着。」": ("show", "linxiulan soft"),
    "「想不明白就说想不明白，别拿话糊弄我。想好了，发个消息就行。」": ("show", "linxiulan calm"),
    "「台子我先不让他们动。」她说，「你想好了告诉我。想不好也没事，我再让他们搬。」": ("show", "linxiulan calm"),
    "「后门的。晚上你走的时候从后门锁，不用绕到前头来。」她把钥匙放在台面上，推到你手边，「下周一，九点。迟到了扣工钱。」": ("show", "linxiulan soft"),
    "「上回说的事，你慢慢想。月底前给我个话就成。不想接也没事，别为难自己。」": ("show", "linxiulan soft"),
    "「来了。后门进，前门灰大。」": ("show", "linxiulan calm"),
    # 沈青（D-085）
    "「你拿回去看看，」她说，「看完了再给姐回话。」": ("show", "shenqing worried"),
    "姐姐脸上的笑僵了一下，很快又回来：「怎么没好？你这两天不是都十一点前睡的吗？」": ("show", "shenqing worried"),
    "她低下头，把抹布又叠了一遍，好一会儿才开口，声音很缓：「没出门啊。那……是不是天太热了？等凉快点儿就好了。没事。姐不怪你。」": ("show", "shenqing worried"),
    "她抬起头看你，眼圈红着，硬挤出一点笑来，比哭还难看：「那你跟姐说，姐不怪你。真的。」": ("show", "shenqing hurt"),
    "「被套先换上吧。」她说，「中午回去我给你炖汤。」": ("show", "shenqing warm"),
    "「路上看车。到了发个消息。」": ("show", "shenqing warm"),
    "「姐这周也累。」她说，「到你这门口，姐本来没想说这个。以前姐总觉着，得先把你这头按住了，心里才有底。你要是不好，姐就像哪儿做错了一样。」": ("show", "shenqing tired"),
    "「可上回你把话说到那个份上，姐回去也想了。姐再急，也不能替你把日子过了。」": ("show", "shenqing warm"),
    "「姐来的时候想过。」她说，「想把表再贴回来，少画几格，不写那么多。姐还以为，这就是让步了。」": ("show", "shenqing warm"),
    "「姐把那张表收起来了。」她说，「没往你门上贴。你要是……你要是哪天觉得能行，跟姐说一声。不行就算了。」": ("show", "shenqing firm"),
    "「上回你换下来的那床被单，姐拿回去洗了，晒了两天，干透了。你晚上盖，还带着太阳味。」": ("show", "shenqing worried"),
    "「到巷口我就下。」姐说，「你上去。我站一会儿就走。」": ("show", "shenqing warm"),
    "「我站一会儿。看灯亮了再走。」": ("show", "shenqing warm"),
    # 许野（D-085）
    "「我是说下了班，还有周末。」他把扳手放下，手背蹭了蹭额头，蹭出一道黑印，「以前还看你在堤上骑车、洗床单，现在窗帘一天拉到晚的。」": ("show", "xuye soft"),
    "「哦，我不是说窗帘。就是随口一问。」他低下头，继续拧螺丝，「你别往心里去。」": ("show", "xuye worried"),
    "他偏过头看你：「你要不要骑一圈？巷子里没人，交警也睡了。」": ("show", "xuye soft"),
    "「回去睡吧。」许野说，「趁天还没亮。」": ("show", "xuye soft"),
    "过了一会儿，他头也不回地补了一句：「你要是不想说话，就别说。我这儿没这个规矩。」": ("show", "xuye soft"),
    "「回去吧。」他说，「我这儿又不是搬走。面还有，想吃就过来。」": ("show", "xuye soft"),
    "「不用回我消息。」他补了一句，「灯我照旧亮着。」": ("show", "xuye soft"),
    "「我不是要查你岗。」他补了一句，声音放轻，「就是……有个动静。」": ("show", "xuye worried"),
    "「那就一直想不起来呗。」他耸了一下肩，「我又不会因为这个跑来找你算账。」": ("show", "xuye calm"),
    "「成。借你吉言。」他拿起汽水瓶，朝你举了一下，「还没到走的时候呢。这话先收着。」": ("show", "xuye soft"),
    "「行了，上去吧。垃圾也扔了，风也吹了。」他冲你摆了摆手，转身推门进屋，门没有关严，留了一条缝。": ("show", "xuye soft"),
    "「先吃。吃完回去睡一觉。有什么事，明天再说。人吃饱了，事儿就小一点。」": ("show", "xuye soft"),
    "许野看了你一眼，没劝，只把碗往你这边推了推：「放着吧。等饿了再吃。」": ("show", "xuye soft"),
    # —— D-086 逐句表情 cue（12 条；补 1-02 / 1-04 / 1-05 / 2-02 / 2-04 尚未覆盖节点；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 老吴（1-02 收尾）
    "「今天那小孩来了？」": ("show", "laowu soft"),
    "「那就慢慢过。」": ("show", "laowu soft"),
    # 许野（1-04 巷口 / 2-04 堤上）
    "「好，」他笑了一下，露出一颗虎牙，「以后好记，秋天割你。」": ("show", "xuye smile"),
    "「巷口那家炒的。多放了一份，我一个人吃不完。」": ("show", "xuye soft"),
    "「客气什么。」他摆摆手，已经蹲回去弄那摊零件了，「回去趁热。」": ("show", "xuye calm"),
    "「回去了。」他先站起来，拍了拍裤子，「明天还得给王大爷送收音机呢。」": ("show", "xuye calm"),
    # 林秀兰（1-05 裁缝铺 / 2-02 裁缝铺）
    "「你自己改过？」": ("show", "linxiulan stern"),
    "「本来就是好的，」她把卷尺往脖子上一挂，「是你自己剪歪了。」": ("show", "linxiulan soft"),
    "「下回准时。」她说，已经转过身去了，「衣裳搁我这儿，不会跑。」": ("show", "linxiulan calm"),
    "「把分好的钉回去，我眼睛不行了，看不见针眼。」她把老花镜往鼻梁上推了推，「你有空就来。没空也不碍事。」": ("show", "linxiulan soft"),
    "「九点。」林秀兰从台子底下抽出一块蓝布，把铁盒盖上，包好，「来不了也没事。门我开着。」": ("show", "linxiulan soft"),
    "「起不来就起不来。」她说，「上午没有，就下午。我是问你，又不是给你派活。」": ("show", "linxiulan soft"),
    # —— D-087 逐句表情 cue（14 条；补 3-01 / 3-02 / 3-05 / 3-08 有立绘节点的尚未覆盖台词；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 老吴·3-01 一早到馆「我就说你今天会来。」（D-098：软 → 笃定 firm）
    "「来了？」他直起腰，扶着后腰，也没问你怎么来得这么早，「我就说你今天会来。」": ("show", "laowu firm"),
    # 林秀兰·3-01 中午铺子门口「来不了也没事。」
    "「就这几卷布，搬不坏。」她把最后一卷塞进架子，拍了拍手，「下周三那包扣子，分不成就下礼拜。水退了再说。」她顿了顿，「来不了也没事。」": ("show", "linxiulan soft"),
    # 许野·3-01 下午蹬三轮来「没睡好？」
    "「你脸怎么白得跟墙皮似的？」他看了你一眼，把车撑好，「没睡好？」": ("show", "xuye soft"),
    # 许野·3-01 搬书把合订本搁歪「得，我搬，你管。」
    "他力气大，一趟能抱两箱。就是放得随便，你得跟在后头重新码。有一回他把一捆合订本搁歪了，你抽出来重摆，他站在旁边看着，摸了摸鼻子：「得，我搬，你管。」": ("show", "xuye soft"),
    # 许野·3-01 b_honest「灯亮着，就说明我那边没事。」
    "过了一会儿，他指了指巷子那头：「我屋门口那盏灯，这几天夜里都亮着。水要是漫过来，灯罩子容易进水，我给它套了只塑料袋。」他把瓶子夹在胳膊底下，站起来，「晚上回来了，路过看一眼。灯亮着，就说明我那边没事。」": ("show", "xuye soft"),
    # 老吴·3-01 涨水递伞「你比我还远一站。」
    "「你近什么近。」老吴把伞往回推，「你比我还远一站。」": ("show", "laowu soft"),
    # 老吴·3-02 c2_explain「你姐啊，是真心疼你。」
    "老吴把搪瓷杯端起来，慢悠悠地说了一句：「你姐啊，是真心疼你。」": ("show", "laowu soft"),
    # 许野·3-05 巷口路灯下「还真下来了。」
    "他看见你，抬了抬下巴：「还真下来了。我以为你睡了。」": ("show", "xuye soft"),
    # 许野·3-05 说起家里吵了一架
    "「知道。」他走了两步才接话，「吵了一架。后来谁也不提了。」": ("show", "xuye tired"),
    # 许野·3-05 石阶上回头「歇会儿？」
    "许野在前头停住，回头看你：「歇会儿？」": ("show", "xuye soft"),
    # 许野·3-05 after_choice「明天下午我出摊。」
    "「明天下午我出摊。」他说，「你要是有空，过来坐。」": ("show", "xuye soft"),
    # 许野·3-05 tail「灯我照旧亮着。」
    "「回去睡吧。」他说，「到了那边，我给你发个地址。我走了以后，灯我照旧亮着。你要是路过，就坐。什么时候都行。」": ("show", "xuye soft"),
    # 许野·3-08 坐下「我也坐会儿。」
    "「我也坐会儿。」他说。": ("show", "xuye soft"),
    # 林秀兰·3-08 坐下「坐吧。我不催你。」
    "「我年轻的时候，也在这堤上坐到半夜过。」她捧着缸子，看着前头，没有往下解释，「坐吧。我不催你。」": ("show", "linxiulan soft"),
    # —— D-088 逐句表情 cue（新增 9 条 + 3 条既有条目改指新表情 = 162 条；新立绘 shenqing tired / xuye smile / linxiulan smile 接入；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 许野·笑开露虎牙（xuye smile；1-04 虎牙笑与 3-03 虎牙笑替换原 soft，3-03 time_slip 回疲惫）
    "「哦对。」他自己先乐了，虎牙又露出来，「你是上班的。我忘了。」": ("show", "xuye smile"),
    "许野笑了，露出一颗虎牙。": ("show", "xuye smile"),
    "有一天，许野忽然说：「十月太赶了。过完年再走也一样。」": ("show", "xuye tired"),
    "「修车，改装。旺季一天能过手十来辆摩托。」他笑了一下，嘴角那颗虎牙露出来，「总比在这儿一单一单地等强。」": ("show", "xuye smile"),
    "「收了两天。收收扔扔，就剩这一个包。」他笑了一声，嘴角那颗虎牙露出来，「原来我这么点家当。」": ("show", "xuye smile"),
    "许野看了一眼你的空碗，说：「蛋得趁热吃。」说完自己先笑了一下，也没等你回。": ("show", "xuye smile"),
    # 林秀兰·眼角笑纹淡笑（linxiulan smile；2-06“好什么好”替换原 soft；4-04 n 线“自己先笑了一下”）
    "你问她往后打算做什么。她拿胶带把纸箱封上，说：「歇着。睡到自然醒。这些年每天早上六点醒，醒了就睡不着，总觉得铺子门没开。往后不用了。」她说完，自己先笑了一下。": ("show", "linxiulan smile"),
    # 沈青·疲惫仍撑着（shenqing tired；3-07 c_yes_1 / c_yes_0 两处；4-03“姐这周也累”替换原 warm）
    "「你早说啊。」她说。声音不大，像是一下子没力气了，「你早跟姐说一句没做到，姐还能吃了你？你非要这么一格一格地糊弄姐。」": ("show", "shenqing tired"),
    "过了好一会儿，她笑了一声，很短，嗓子里干干的。": ("show", "shenqing tired"),
    # —— D-089 逐句表情 cue（新增 10 条 + 1 条既有条目改指新表情 = 172 条；新立绘 shenqing smile / laowu smile 接入；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 老吴·乐了笑开（laowu smile；3-01“这个你也惦记着”替换原 soft；“管你两顿”新增）
    "老吴在雨里乐了：「管。管你两顿。」": ("show", "laowu smile"),
    # 沈青·真心的笑（shenqing smile；1-06“苗苗都比你上心” / 2-05“哪有不好的道理” / 4-03 接过袋子）
    "姐姐在旁边看着，笑着叹了口气，声音轻快了些：「看，苗苗都比你上心。」": ("show", "shenqing smile"),
    "姐姐的眼睛一下子亮了。她低头给你碗里又夹了一块排骨，筷子顿了一下，才笑着说：「我就说吧。每天按表来，哪有不好的道理。」": ("show", "shenqing smile"),
    "你伸手接过袋子。帆布洗得发软，太阳味从袋口透出来。你说：「谢谢姐。」她笑了一下，眼角的细纹挤在一起。": ("show", "shenqing smile"),
    # 沈青·担忧（1-06 追问医院 / 递表前问苗苗）
    "「什么叫还是那样？」姐姐把声音放轻了一点，「你姐不是外人。是药没调，还是让你接着吃？」": ("show", "shenqing worried"),
    "「对，这是小姨的。」姐姐摸了摸她的头，眼睛看着你，「行吗，小禾？」": ("show", "shenqing worried"),
    # 沈青·温和（4-07 e_a1 门口叮嘱“菜在冰箱”）
    "「菜在冰箱。你要是今天不想做饭，就点外卖，别饿着。」": ("show", "shenqing warm"),
    # 许野·疲惫（4-07 e_b2 窗帘拉着“过年再走”）
    "「那个，我可能过年再走。过完年再说。」": ("show", "xuye tired"),
    # 林秀兰·平静 / 审视（4-07 e_c1 留台子三个月、试分扣子）
    "「头我不留了，台子给你留三个月。能不能干下去，看你自己。」": ("show", "linxiulan calm"),
    "「这筐大的分得不对。」": ("show", "linxiulan stern"),
    # —— D-090 逐句表情 cue（新增 17 条 = 189 条；重点覆盖新背景节点 2-09 / 3-04 / 4-01 / 4-07 与 3-01 / 3-07；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 林秀兰·柔和（2-09 铜扣 / 4-07 E-C2 租个能晒到太阳的屋子）
    "缝纫机响了一阵，停了。她端起搪瓷缸子喝了口水，从袋子底下翻出一颗掉了漆的铜扣，托在手心里看了看：「这个还结实。擦擦还能用。」": ("show", "linxiulan soft"),
    "林秀兰也没多问省城在哪儿、工作做什么、一个月多少钱。她只在你转身的时候说了一句：“到了那边，租个能晒到太阳的屋子。”": ("show", "linxiulan soft"),
    # 林秀兰·平静（2-09 新扣子 / 3-04 卷帘门半尺 / 4-01 半拉卷帘门底下出声）
    "「下周三进一批新扣子，」她拔了电熨斗的插头，「你要是有空，来帮我点点数。没空也没事。」": ("show", "linxiulan calm"),
    "卷帘门从底下往上拉了半尺，停了一下，又拉了一截，拉到人的胸口那么高。林秀兰弯着腰站在门里头，一只手撑着卷帘门的边沿。": ("show", "linxiulan calm"),
    "「站在外头做什么。」林秀兰的声音从半拉的卷帘门底下传出来，哑的，像砂纸轻轻蹭过木头，「进来。门别往上推了，就这么开着。」": ("show", "linxiulan calm"),
    # 沈青·温和（2-09 先喝汤 / 下礼拜再来 / 3-07 先吃饭 / 2-05 打包排骨）
    "桌上的汤还在砂锅里咕嘟着。冬瓜炖得透亮，排骨一夹就离了骨。姐姐给你盛了满满一碗，又往里夹了最大的一块：「先喝汤。」": ("show", "shenqing warm"),
    "走的时候，姐姐追到楼道口，往你手里塞了一只保鲜盒，里头是大半锅剩汤：「下礼拜再来。」": ("show", "shenqing warm"),
    "姐姐也没有等你答。她把筷子拿起来，重新摆到你手边：「先吃饭吧。菜都凉了。」": ("show", "shenqing warm"),
    "姐姐从厨房拎出一个保鲜盒，装了满满一盒排骨，又拿袋子套了两层，塞进你的帆布包：「回去热一热就能吃。」": ("show", "shenqing warm"),
    # 沈青·真心的笑（2-09 最小的一只）
    "姐姐笑了一声：「怎么你小姨分到最小的一只。」": ("show", "shenqing smile"),
    # 许野·柔和（2-09 摸螺 / 十月去云南）
    "他走在前面，步子不快，时不时蹲下去，把手探进泥窝里一摸，摸出一个螺来，在桶沿上磕掉泥：「你看，这个这么大。」": ("show", "xuye soft"),
    "「十月去云南，」他忽然说，又像是说给自己听的，「那边也有江。」": ("show", "xuye soft"),
    # 许野·笑开露虎牙（2-09 比我会挑）
    "「行啊。」他凑过来看了一眼，笑出虎牙，「比我会挑。」": ("show", "xuye smile"),
    # 许野·平静（2-09 炒螺蛳）
    "「螺蛳我会炒。」他想了想，「别的就不会了。」": ("show", "xuye calm"),
    # 老吴·温和 / 疲惫 / 严肃（3-01 涨水：握手 / 回家看老伴 / 拦许野上楼）
    "「哦——好，好。」老吴点了点头，伸手跟许野握了一下，握完了才发现自己手上是湿的，「那这袋放这儿。放这儿。」": ("show", "laowu soft"),
    "老吴看了看表，又看了看外头的雨：「我得回去一趟。老伴儿一个人在家，腿脚不利索。」": ("show", "laowu tired"),
    "「楼上的活，轮不到你。」老吴摆摆手。": ("show", "laowu stern"),
    # —— D-091 新增 11 条（老吴 calm 3 / 沈青 firm 1 / 沈青 tired 1 / 许野 calm 3 / 林秀兰 stern 3）——
    "八点五十，你到了图书馆老馆门口。老吴已经开了门，正一手端着搪瓷杯，一手拧阅览室的灯。": ("show", "laowu calm"),
    "午饭在馆里的小厨房热。昨天剩的米饭，加一个鸡蛋，一勺酱油。老吴坐在对面吃他带的饭盒，两个人谁也没说话，只有筷子碰饭盒的声响。": ("show", "laowu calm"),
    "雨下得密，台阶底下很快积了一片。老吴在门口站住，摸了摸口袋，又往馆里看。": ("show", "laowu calm"),
    "「就一趟？」姐姐那边顿了顿，「行。你听姐说：走堤下街，别走堤上。水边一步都别去。」": ("show", "shenqing firm"),
    "「……姐先坐一会儿。你先别说话。」": ("show", "shenqing tired"),
    "许野头也没抬：「吵着你了？」": ("show", "xuye calm"),
    "许野：「太阳出来了。你车闸我给你紧了，骑着还行。」": ("show", "xuye calm"),
    "「老样子。两份，一份多放辣。」许野回头看你，「你那份，辣少点？」": ("show", "xuye calm"),
    "「哑了？」林秀兰等了一会儿，见你还是没吭声，把老花镜摘下来擦了擦，「行。回去想想。想好了再说。」": ("show", "linxiulan stern"),
    "秀兰裁缝铺门口也垒了沙袋。卷帘门拉到一半，林秀兰在里头，把一捆一捆的布往高架子的最上层码。她听见脚步声，也没回头：「看什么。你的书搬完了？」": ("show", "linxiulan stern"),
    "你说了句“谢谢林师傅”。林秀兰摆摆手，没抬头：「谢什么。干活吧，东家还等着呢。」语气跟平常一样，像刚才那句话只是顺嘴。": ("show", "linxiulan stern"),
    # —— D-092 新增 11 条 + 改指 1 条（老吴 worried 2 / 沈青 hurt 2 / 沈青 firm 1 / 沈青 warm 2 / 许野 soft 3 / 林秀兰 soft 1）——
    "「昨晚没睡？」老吴看了你一眼，「脸色比墙皮还白。」": ("show", "laowu worried"),
    "老吴看看你，又看看雨，最后没再争。他撑着伞下了台阶，走出去几步，回头喊：「门关严。水再涨就都别管了，人先回去！」走了几步，又补了一句，「你那脸色，回去早点睡。」": ("show", "laowu worried"),
    "她的眼圈慢慢红了，别过脸去，拿手背按了一下眼角，才转回来。": ("show", "shenqing hurt"),
    "「你怎么……」她的声音有点哑，「你怎么不早跟姐说。」": ("show", "shenqing hurt"),
    "你说了“谢谢姐”。声音出来有点哑，自己都吓了一跳。姐侧过头看了你一眼，说：「跟我客气什么。」语气不怎么温柔，像在说一件早就定好的事。": ("show", "shenqing firm"),
    "姐低头看了一眼，没推回来，只是往你这边又靠了半步。伞面晃了一下，雨水顺着伞骨甩出去，落在马路上。": ("show", "shenqing warm"),
    "姐的嘴角松了一点。她“哦”了一声，像是把心口那块悬着的东西放下来了一半。可她的目光还在你脸上停着，看了两秒，又往你身后的屋子里看了一眼——看见床没叠，桌角搁着半杯水。": ("show", "shenqing warm"),
    "他冲老王喊了一嗓子「加个蛋」，然后从筷筒里抽出两双一次性筷子。他掰筷子的时候很用力，“啪”一声，木刺扎了一下大拇指，他拿指甲掐掉，把两双筷子并齐，推到你面前。": ("show", "xuye soft"),
    "「我跟你约个事。每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」": ("show", "xuye soft"),
    "「我这儿有床。……你不回去也行。」": ("show", "xuye soft"),
    "「我三十多岁那年，也在屋里坐了两个月。」她慢慢地说，「后来我就想，能不能开半天是一半天。开得了就开，开不了，就挂那块牌子。」": ("show", "linxiulan soft"),
    # —— D-093 新增 10 条（林秀兰 worried 2 / soft 2 / calm 1 / stern 1 / 许野 firm 2 / soft 1 / worried 1）——
    "「你要不要接？」她问。": ("show", "linxiulan worried"),
    "你站起来说走。林秀兰把你送到门口，说：「路上下雨就躲一躲，别淋着。」": ("show", "linxiulan worried"),
    "「一周来三天。早上九点到下午四点。按件算，一礼拜三四十块，多劳多得。先干三个月，三个月以后你还想干，咱们再谈。干不下去，也没什么。」": ("show", "linxiulan soft"),
    "「凉了就再倒。」林秀兰说了一句，低头接着捆她的报纸。": ("show", "linxiulan calm"),
    "林师傅：「今儿铺子开着。路过就进来坐，不路过也没事。」": ("show", "linxiulan soft"),
    "「我跟他们讲了，台子先别动。」林秀兰抬起眼皮看着你，「你要是想接，我给你留个头。」": ("show", "linxiulan stern"),
    "「我不问你在干嘛，也不问你这天过得怎么样。你就发一个字。我回一个字。证明一下今天这人还在，就行。」": ("show", "xuye firm"),
    "「最低限度的。」他说，「比没有强。」": ("show", "xuye firm"),
    "许野点点头，没什么意外的样子：「那就记不住。想起来再发。」": ("show", "xuye soft"),
    "许野等了你几秒，见你不说话，自己先把话岔开了：「行吧。不急着今天说。从明天开始也行。」": ("show", "xuye worried"),
    # —— D-094 新增 20 条（show 14 / hide 2 / bg 4；1-07 / 2-03 / 2-04 接入补齐）——
    # 1-07 退水滩涂：许野（立绘由 label 块 scene_start 显示）
    "「水退了也挺好看的。」许野说。": ("show", "xuye soft"),
    "他递过来的时候碰到了你的手指，顿了一下：「你手怎么这么凉。」": ("show", "xuye worried"),
    "「以前在省城修车，」他站起来，把螺壳随手递给你，「哪有工夫看这些。回来这三年，大水没见着几回，滩涂倒是年年看好几遍。」": ("show", "xuye soft"),
    "他说完，自己先觉得这说法有点好笑，笑了一声，露出虎牙。": ("show", "xuye smile"),
    "「你问得跟查户口似的。」他笑了一声，也没生气。": ("show", "xuye smile"),
    # 2-03 梅雨：4 段换景（单间阴天 → 图书馆阅览室 → 堤下街梅雨 → 单间夜）+ 老吴
    "梅雨下了三天。": ("bg", "bg_room_overcast"),
    "馆里也潮。阅览室靠墙那排书架摸上去发凉，书页软塌塌的，翻的时候没有平时那种脆响。": ("bg", "bg_library_reading"),
    "「中午趴一会儿。别硬扛。」": ("show", "laowu soft"),
    "「这雨下得，」他把一摞书往架子里推，「书都要返潮。你上午把窗户关小一点，别让雨扑进来。」": ("show", "laowu calm"),
    "雨到晚上还没停。": ("hide", "laowu"),
    "下班的时候，你专门绕到堤上站了一会儿。河面比星期六高了两格，水位标尺旁边多了一圈湿漉漉的水痕，涨上去，又落回去了一点点。钓鱼的位置空着，只剩一个插在地上的塑料桶。": ("bg", "bg_street_rain"),
    "回屋，换下潮袜子。屋里东西好像又多了：晾不干的衣服、没来得及倒的垃圾、桌上的旧书。": ("bg", "bg_room_night"),
    # 2-04 外号：许野在门槛上就已出场（前段补表情，结尾 hide）
    "许野盘腿坐在门槛上，手里拿着把螺丝刀，抬头看见你，露出一颗虎牙。": ("show", "xuye smile"),
    "「哟，藏经阁肯下来了。」": ("show", "xuye smile"),
    "「那叫什么？叫沈禾多生分。」他拧了一下螺丝，又拔下来，「你天天在一屋子旧书里待着，不是藏经阁是什么。」": ("show", "xuye smile"),
    "他抬眼看了看你：「你今天这脸，怎么跟刚从水里捞出来似的。又没睡？」": ("show", "xuye worried"),
    "「成了。」他直起腰，脸上带点得意，「还有声儿呢。」": ("show", "xuye smile"),
    "「今年十月，我就走了。」他说，「去云南。那边有个修摩托的改装店，包吃住。」": ("show", "xuye calm"),
    "「说了三年了。」他自己先笑了，「我知道。去年是去年，前年是前年。」": ("show", "xuye smile"),
    "回到家，你洗了把脸，躺下了。": ("hide", "xuye"),
    # —— D-095 新增 6 条（1-01 表情 1；1-08 换景 2；4-06 换景 2；4-08 换景 1；均为原文整句）——
    "「来了。」他说。": ("show", "laowu soft"),
    "然后你站起来，把纸照原样折好，塞回去，把手机揣回兜里，往洪闸巷走。": ("bg", "bg_alley_night"),
    "上到三楼，你掏钥匙开门。屋里和你早上走的时候一样，水池里的碗还泡着。": ("bg", "bg_room_night"),
    "经过巷口，卖炒粉的摊子已经支起来了。油烟混着桂花的味道，有点怪，又有点让人踏实。": ("bg", "bg_alley_stall_night"),
    "进了门，你把钥匙放在鞋柜上，站了一会儿，才想起来开灯。": ("bg", "bg_room_night"),
    "你从堤上走下去，走进那条亮着灯的街。": ("bg", "bg_alley_night"),

    # —— D-096 重点台词表情 cue 扩面（新增 17 条；只切表情，不改文本、变量、门槛与结局；字符串与 ink_generated/*.rpy 原文逐字一致）——
    # 1-06 姐姐递表核心句「你只要做到这些，肯定就缓过来了」
    "「先做一个月。」她顿了顿，又补了一句，「你只要做到这些，肯定就缓过来了。」": ("show", "shenqing firm"),
    # 1-06「姐信你」
    "「嗯！」姐姐应得很快，像怕你反悔，「姐信你。」": ("show", "shenqing smile"),
    # 2-02 林秀兰头也没抬问「中午吃了没？」
    "「中午吃了没？」她问，头也没抬。": ("show", "linxiulan soft"),
    # 3-07 沈青哑声追问「是不是想着，只要姐看了高兴，就能消停一点？」
    "「小禾。」她开口了，声音有点哑，「姐问你一句。你打这些勾的时候……是不是想着，只要姐看了高兴，就能消停一点？」": ("show", "shenqing hurt"),
    # 3-07 沈青「你怕姐失望……姐还当你是在跟姐配合」
    "「你怕姐失望，怕到连一句『没做到』都不敢说。」她低头看着那张表，声音慢下来，「表画得越细，你越不敢说。姐还当你是在配合。」": ("show", "shenqing tired"),
    # 4-02 许野约定「你发‘在’，我回‘嗯’……别的都不问」
    "「你发‘在’，我回‘嗯’。哪天你发不了，就发‘今天不行’。我也回你一个‘嗯’。别的都不问。」": ("show", "xuye firm"),
    # 4-02 许野「那今天不算」打样
    "「那今天不算。」他说，「从明天开始。十点前。我给你打个样。」": ("show", "xuye smile"),
    # 4-03 沈青「不贴了？」
    "「不贴了？」她问。": ("show", "shenqing worried"),
    # 4-03 沈青「……成。姐等你消息。你不发，姐就不来」
    "「……成。」她点头，点得很慢，「姐等你消息。你不发，姐就不来。」": ("show", "shenqing warm"),
    # 4-04 林秀兰「铺子我盘给隔壁了，月底交钥匙」
    "「铺子我盘给隔壁了，月底交钥匙。」": ("show", "linxiulan calm"),
    # 4-04 林秀兰交代台子与零活「给你留三个月」
    "「卷尺、划粉、扣子盒，都搁在台子左边第二个抽屉。缝纫机我要搬走，那是我自己的。台子、抽屉，还有柜台上接的零活，给你留三个月。」": ("show", "linxiulan soft"),
    # 4-05 沈青「站一会儿……你放心，不上楼」
    "「站一会儿。」她看着前面，「你放心，不上楼。」": ("show", "shenqing warm"),
    # 4-05 许野重新拿筷子
    "许野看见了，说：「我重新给你拿一双。」你说不用，他已经抽了一双新的过来，放在你手边，把那副掰坏的收走了。": ("show", "xuye soft"),
    # 4-07 E-A2 沈青「我就说吧，按表来总是有用的」
    "姐回头看你，压低声音，眼睛里亮亮的：“我就说吧，按表来总是有用的。”": ("show", "shenqing smile"),
    # 4-07 E-B1 许野「你发你的，我回我的。不耽误」
    "“你也别多想。我又不是什么重要的人。”他说完自己笑了一下，觉得这话有点酸，补了一句，“我的意思是，你发你的，我回我的。不耽误。”": ("show", "xuye tired"),
    # 4-07 E-C2 林秀兰交代后门钥匙「要往左多带半圈」
    "你把后门钥匙从钥匙串上取下来，递到她手里。她接过去，在掌心里掂了一下，说：“这把锁起雾天爱卡，要往左多带半圈。”": ("show", "linxiulan calm"),
    # 4-07 E-A1/E0-A 沈青门口「我买了菜……放门口就走」
    "「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」": ("show", "shenqing worried"),
    # —— D-097 重点台词表情 cue（12 条；含 3 个新表情：沈青 stern / 许野 hurt / 林秀兰 firm）——
    # 2-08 沈青 绷着脸
    "「你糊弄姐？」声音一下子高了上去。她自己也被吓了一跳，压低了些：「姐天天惦记你这张表，一格一格地问，你就这么糊弄姐？」": ("show", "shenqing stern"),
    # 3-03 许野 受伤（笑意收起）
    "他把身子转回去，眼睛又落到屏幕上：「我也歇两天。咱俩都歇歇。」": ("show", "xuye hurt"),
    # 4-04 林秀兰 把话说定
    "「行。你回去想。月底前给我个话。」": ("show", "linxiulan firm"),
    # 1-04 许野 担忧
    "他抬头看了你一眼：「你脸怎么这么白？没吃早饭啊？」": ("show", "xuye worried"),
    # 1-05 林秀兰 担忧
    "针停了。林秀兰头也没回：「昨晚没睡？」": ("show", "linxiulan worried"),
    # 2-05 沈青 担忧
    "她说着，声音低下去，瞟了一眼妈和二姨，把后半句咽了回去。再开口时，带着一点小心：「是不是这几天太热了，没睡好？药按时吃了没有？」": ("show", "shenqing worried"),
    # 3-04 林秀兰 疲惫
    "「不是头一回了，也不是最后一回。」": ("show", "linxiulan tired"),
    # 3-07 沈青 笃定
    "「你不是想骗姐。」她说得很慢，像是一边想一边说，「你是怕姐。不对——你是怕姐失望。怕姐一失望，就不管你了。」": ("show", "shenqing firm"),
    # 3-08 许野 温和
    "过了一会儿，他说：「堤上夜里风硬。坐久了，肩膀要受凉。」": ("show", "xuye soft"),
    # 4-07 许野 疲惫
    "许野夹了一筷子粉，吹了吹：“还没定。走之前跟你说。”": ("show", "xuye tired"),
    # 4-03 沈青 稳定（warm）
    "「可姐这张嘴，还是没忍住。」她指了指自己的嘴，轻轻拍了一下，「你继续说。姐听着。」": ("show", "shenqing warm"),
    # 4-04 林秀兰 平静
    "「我也不是非留给谁。没人接，就让他们搬走，省得占地方。」": ("show", "linxiulan calm"),
    # —— D-098 重点台词表情 cue（12 条新增；老吴 4 / 第四幕收束 8；新表情 laowu firm 另重挂 1 条既有 cue）——
    # 1-02 老吴 换季清点（新语音 v_wu_a102_inventory）
    "「换季清点，」他把一摞书往你这边推了推，「二楼那批旧的先过一遍。编号乱的，重贴。书放对了就行，别的不用管。」": ("show", "laowu calm"),
    # 2-03 老吴 搬除湿机（出场）
    "老吴把二楼那台旧除湿机搬了下来，插上电，机器嗡地一声响起来，像个老头清了清嗓子。": ("show", "laowu calm"),
    # 3-01 老吴 雨中拖蛇皮袋（在台阶下抬头前）
    "老吴正弯着腰，拖一只湿了半边的蛇皮袋。裤脚卷到膝盖上头，一只脚踩在台阶下的水里，那只搪瓷杯搁在台阶最高一级，还在冒热气。": ("show", "laowu tired"),
    # 3-01 老吴 忘带伞（新语音 v_wu_a301_forgot）
    "「早上出门天好。忘了。」": ("show", "laowu soft"),
    # 4-05 沈青 门口问有没好好吃饭
    "她提着一袋苹果，站在门口，没进来。说了一会儿话：早点睡，别总关在屋里，白天出去走走，晒晒太阳；又说她托人问了社区那边有没有什么活动。临走的时候，她把苹果放在鞋柜上，往里看了一眼，说：「你最近是不是又没好好吃饭。」": ("show", "shenqing worried"),
    # 4-05 林秀兰 交代分扣子
    "「扣子按颜色分。深色的放左边这格，浅色的放右边。别串色。分完再叫我。」": ("show", "linxiulan calm"),
    # 4-05 林秀兰「手上有事做」
    "你“嗯”了一声，把红扣子放进左边的格子。林秀兰说：「那就好。手上有事做，人就不容易胡思乱想。」她说完，低头换了线。": ("show", "linxiulan soft"),
    # 4-05 林秀兰「想不明白就别硬想」
    "你“嗯”了一声，说再想想。她点头：「行。想不明白就别硬想。也不是什么非做不可的事。」": ("show", "linxiulan soft"),
    # 4-07 沈青 电话里松口气
    "“那就好。”姐在那头长长出了一口气，“那姐就放心了。下周姐给你带新被单，啊。”": ("show", "shenqing warm"),
    # 4-07 许野「发给我就行」
    "你问他。话一出口，你自己先愣了。许野也愣了一下，然后低头笑了笑：“发给我就行。人在不在，手机总是在的。”": ("show", "xuye soft"),
    # 4-07 林秀兰 递面「吃吧」
    "“吃吧。吃完把门带上。”": ("show", "linxiulan soft"),
    # 4-07 林秀兰 交钥匙后送别「车不等人」
    "“走吧。车不等人。”": ("show", "linxiulan calm"),
    # —— D-099 重点台词表情 cue（12 条新增；林秀兰 4 / 沈青 4 / 许野 4；字符串与 ink_generated/*.rpy 原文逐字一致、全库唯一）——
    # 1-05 林秀兰 夸自家手艺
    "「秀兰的手艺。」她点点头，像在夸自家的东西。": ("show", "linxiulan smile"),
    # 2-02 林秀兰 第一次叫住你分扣子
    "「进来。帮我把这筐扣子分了。」": ("show", "linxiulan calm"),
    # 2-06 林秀兰「好不好的，我不也这么过了这些年。」
    "「好不好的，我不也这么过了这些年。」": ("show", "linxiulan calm"),
    # 4-01 林秀兰「开半天也是开……谁也不欠谁的」
    "「我就想，开半天也是开。开半天，下午回去躺着，谁也不欠谁的。」": ("show", "linxiulan soft"),
    # 3-07 沈青「姐不知道该怎么接你这句话……姐没想到这一层。」
    "「姐不知道该怎么接你这句话。」她说，「姐想了两个月，就想着把这张表再画细一点。这一层，姐没想到。」": ("show", "shenqing hurt"),
    # 4-03 沈青 收住话头「你看，又来了。姐不说了。」
    "「你听姐说——」话到嘴边，她自己先顿住了，摆了摆手，「你看，又来了。姐不说了。」": ("show", "shenqing worried"),
    # 4-03 沈青 门口叮嘱「姐就不进去了」
    "「姐就不进去了。」她退后半步，「被单你记得铺上。窗户别老关着，太阳好的时候开一开。」": ("show", "shenqing warm"),
    # 4-05 沈青 雨天站台「你不想说就不说……我在这儿站一会儿再走」
    "「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」": ("show", "shenqing warm"),
    # 1-04 许野 把炒粉塞给你「下次你买，买两份」
    "「说了付过了。」他把盒子往你手里一塞，「下次你买，买两份。」": ("show", "xuye smile"),
    # 3-03 许野 递伞叮嘱「台阶滑。回去慢点。」
    "「台阶滑。回去慢点。」": ("show", "xuye soft"),
    # 4-02 许野 约定说明「字面意思……证明一下今天人还在。」
    "「字面意思。」他清了清嗓子，「以后每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」": ("show", "xuye soft"),
    # 4-02 许野 拍板约定「那就这么说定了。」
    "「成。」他把嘴里的东西咽下去，「那就这么说定了。」": ("show", "xuye firm"),
}
# 立绘互斥：同一右侧机位只站一个人（换人时先收起其他人）
define LW_VISUAL_CHAR_TAGS = ("shenqing", "linxiulan", "xuye", "laowu")

# 每个场景进入时的初始背景（D-080 起 33 个试读场景 + 1-03 示例 + CW-02 演示全部有背景）
define LW_VISUAL_BG = {
    "a1_01": "bg_dike_morning",
    "a1_02": "bg_library_reading",
    "a1_04": "bg_alley_dusk",
    "a1_05": "bg_tailor_morning",
    "a1_06": "bg_sister_sunday",
    "a1_07": "bg_mudflat_dusk",
    "a1_08": "bg_dike_dusk",
    "a2_01": "bg_room_night_table",
    "a2_02": "bg_tailor_afternoon",
    "a2_03": "bg_street_rain",
    "a2_04": "bg_room_night",
    "a2_05": "bg_sister_feast",
    "a2_06": "bg_tailor_afternoon_july",
    "a2_07": "bg_courtyard_night",
    "a2_08": "bg_room_morning_july",
    "a2_09": "bg_room_night_summer",
    "a3_01": "bg_gauge_morning",
    "a3_02": "bg_room_morning",
    "a3_03": "bg_xuye_room",
    "a3_04": "bg_tailor_closed_autumn",
    "a3_05": "bg_alley_night",
    "a3_06": "bg_dike_morning_receded",
    "a3_07": "bg_sister_home_noon",
    "a3_08": "bg_dike_steps_night",
    "a3_09": "bg_room_august",
    "a4_01": "bg_room_morning",
    "a4_02": "bg_alley_night",
    "a4_03": "bg_room_autumn",
    "a4_04": "bg_tailor_workbench",
    "a4_05": "bg_alley_autumn",
    "a4_06": "bg_dike_october",
    "a4_07": "bg_dike_autumn",
    "a4_08": "bg_dike_evening",
    # 前引 0-00《四样东西》（D-110）：单间·凌晨 → 天发灰 → 第一幕单间·晨
    "p_00": "bg_room_night",
    # 1-03 示例场景（不在 33 场景表内，从主菜单演示入口进入）
    "s_1_03": "bg_room_night",
    # CW-02 演示占位段落（原型专用）
    "s_cw02": "bg_dike_night",
}

init python:

    def lw_show_sprite(name):
        """右侧机位显示一张立绘；同一机位只站一个人（先收起其他角色，D-081）。"""
        for tag in LW_VISUAL_CHAR_TAGS:
            if not name.startswith(tag + " "):
                renpy.hide(tag)
        renpy.show(name, at_list=[lw_sprite_right])

    def lw_visual_on_text(what):
        """按台词原文触发立绘显示/隐藏或换景（LW_VISUAL_TEXT_CUES，D-081；D-094 起支持 bg 动作）。"""
        cue = LW_VISUAL_TEXT_CUES.get(what or "")
        if not cue:
            return
        try:
            if cue[0] == "show":
                lw_show_sprite(cue[1])
            elif cue[0] == "hide":
                renpy.hide(cue[1])
            elif cue[0] == "bg":
                lw_swap_bg(cue[1])
        except Exception:
            pass

    def lw_visual_text_callback(event, interact=True, **kwargs):
        if event == "begin":
            try:
                lw_visual_on_text(kwargs.get("what", ""))
            except Exception:
                pass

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
        """随剧情节点切换背景 / 立绘（由 label_callback 调用；D-066 / D-068 / D-069 / D-080 扩展）。

        D-080：16 个原来只剩 bg paper 的场景 + 1-03 示例全部接入 AI 临时背景，
        并按剧情节点（换地点 / 换时间段）切换；不再把 `bg paper` 当作场景底。
        """
        k = store.lw_current_visual_scene

        if k == "p_00":
            # 前引：凌晨（夜单间）→ dawn 段换阴天单间（天开始灰）
            if label_name in ("ink_p_00_dawn", "ink_p_00_arrange_row", "ink_p_00_arrange_back",
                              "ink_p_00_end_scene"):
                lw_swap_bg("bg_room_overcast")

        elif k == "s_1_03":
            # 1-03《九点四十》：洪闸巷 5 号楼 3 楼单间·夜
            if label_name == "ink_sample_scene_entry":
                lw_swap_bg("bg_room_night")

        elif k == "s_cw02":
            # CW-02 演示占位段落：堤上深夜
            if label_name == "ink_cw02_stub_entry":
                lw_swap_bg("bg_dike_night")

        elif k == "a1_01":
            # 1-01 闹钟：单间晨（scene_start）→ 安澜堤·晨（walk_dike）→ 堤下街·早市（walk_lane，D-088）→ 标尺堤上（dike_mark）
            if label_name == "ink_a1_01_scene_start":
                lw_swap_bg("bg_room_morning")
            elif label_name in ("ink_a1_01_walk_dike", "ink_a1_01_look_river", "ink_a1_01_look_people", "ink_a1_01_dike_seat"):
                lw_swap_bg("bg_dike_morning")
            elif label_name == "ink_a1_01_walk_lane":
                lw_swap_bg("bg_lane_market")
            elif label_name == "ink_a1_01_dike_mark":
                lw_swap_bg("bg_dike_morning")

        elif k == "a1_02":
            # 1-02 电话：图书馆借阅室·白天，老吴全程在场（D-081）
            if label_name == "ink_a1_02_scene_start":
                renpy.show("laowu calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a1_02_scene_end":
                renpy.hide("laowu")

        elif k == "a1_04":
            # 1-04 巷口：傍晚巷口（7 号楼门口）→ 上楼回屋（许野在自报家门那句出场，见 LW_VISUAL_TEXT_CUES）
            if label_name == "ink_a1_04_scene_start":
                lw_swap_bg("bg_alley_dusk")
            elif label_name == "ink_a1_04_upstairs":
                lw_swap_bg("bg_room_night")
            elif label_name == "ink_a1_04_scene_end":
                renpy.hide("xuye")

        elif k == "a1_05":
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

        elif k == "a1_07":
            # 1-07 退水滩涂：傍晚滩涂（bg_mudflat_dusk 初始）；许野全程在场（D-094 补接立绘）
            if label_name == "ink_a1_07_scene_start":
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a1_07_scene_end":
                renpy.hide("xuye")

        elif k == "a1_08":
            # 1-08 第一格：安澜堤（水位标尺旁）·暮
            if label_name == "ink_a1_08_scene_start":
                lw_swap_bg("bg_dike_dusk")

        elif k == "a2_02":
            if label_name == "ink_a2_02_scene_start":
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_02_scene_end":
                renpy.hide("linxiulan")

        elif k == "a2_04":
            # 2-04 外号：单间夜 → 出门上堤看月亮（b_sleep / b_silent 回到屋内，沿用单间夜）；b_out 起许野在场（D-081）
            if label_name == "ink_a2_04_b_out":
                lw_swap_bg("bg_mudflat_night")
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_04_scene_end":
                renpy.hide("xuye")

        elif k == "a2_07":
            # 2-07 修不好的：夏夜下楼，看许野修东西（D-081 许野立绘）
            if label_name == "ink_a2_07_going_down":
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_07_tail":
                renpy.hide("xuye")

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
            # 2-08 提前的勾：洪闸巷 5 号楼单间·上午
            if label_name == "ink_a2_08_saw_table":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_08_scene_end":
                renpy.hide("shenqing")

        elif k == "a2_09":
            # 2-09 蝉：单间夜 → 周末选择各自的去处 → 安澜堤·夏暮（收束）
            if label_name == "ink_a2_09_w_a":
                lw_swap_bg("bg_sister_home_summer")
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_09_w_b":
                lw_swap_bg("bg_mudflat_day")
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_09_w_c":
                lw_swap_bg("bg_tailor_summer")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a2_09_w_none":
                lw_swap_bg("bg_room_night_summer")
                renpy.hide("shenqing")
                renpy.hide("linxiulan")
            elif label_name == "ink_a2_09_tail":
                renpy.hide("shenqing")
                renpy.hide("linxiulan")
                lw_swap_bg("bg_dike_summer_evening")

        elif k == "a3_01":
            # 3-01 涨水：堤上晨 → 图书馆门口沙袋 → 二楼整理室 → 堤下街积水 → 馆门口雨 → 堤上·暮
            # D-081：老吴（library_arrive / moving_books）→ 林秀兰（noon_street 裁缝铺门口）→ 许野（xuye_arrives 起）
            if label_name == "ink_a3_01_levee_morning":
                lw_swap_bg("bg_gauge_morning")
            elif label_name == "ink_a3_01_library_arrive":
                lw_swap_bg("bg_library_flood")
                lw_show_sprite("laowu calm")
            elif label_name == "ink_a3_01_moving_books":
                lw_swap_bg("bg_library_rain")
                lw_show_sprite("laowu calm")
            elif label_name == "ink_a3_01_noon_street":
                lw_swap_bg("bg_street_flood")
                lw_show_sprite("linxiulan calm")
            elif label_name in ("ink_a3_01_xuye_arrives", "ink_a3_01_rain_and_umbrella", "ink_a3_01_pause_steps",
                                "ink_a3_01_b_honest", "ink_a3_01_b_busy", "ink_a3_01_b_silent"):
                lw_swap_bg("bg_library_flood")
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a3_01_books_with_xuye":
                lw_swap_bg("bg_library_rain")
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a3_01_tail":
                lw_swap_bg("bg_dike_dusk")

        elif k == "a3_02":
            # 3-02 占线：单间上午 → 上午十点图书馆二楼整理室（老吴在场，D-081）→ 傍晚馆门口 → 夜里单间
            if label_name == "ink_a3_02_call2":
                lw_swap_bg("bg_library_rain")
                lw_show_sprite("laowu calm")
            elif label_name == "ink_a3_02_call2_after":
                lw_swap_bg("bg_library_rain")
                renpy.hide("laowu")
            elif label_name in ("ink_a3_02_call3", "ink_a3_02_c3_short", "ink_a3_02_c3_boundary"):
                lw_swap_bg("bg_library_flood")
            elif label_name in ("ink_a3_02_call4", "ink_a3_02_call4_again", "ink_a3_02_call4_ask",
                                "ink_a3_02_c4_perform", "ink_a3_02_c4_honest", "ink_a3_02_c4_silent",
                                "ink_a3_02_tail"):
                lw_swap_bg("bg_room_night")

        elif k == "a3_03":
            # 3-03 四天：7 号楼 1 楼许野出租屋（D-081：scene_start 疲惫 → day_one 起平静）→ b_leave 上堤（雨夜）→ tail_talk 回到 5 号楼
            if label_name == "ink_a3_03_scene_start":
                lw_show_sprite("xuye tired")
            elif label_name == "ink_a3_03_day_one":
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a3_03_b_leave":
                lw_swap_bg("bg_dike_night")
            elif label_name == "ink_a3_03_tail_talk":
                lw_swap_bg("bg_room_morning")

        elif k == "a3_04":
            # D-081：卷帘门拉到胸口高（c_knock）→ 门外半开的铺子；c_knock_1 让你进屋（bg_tailor_open + 林师傅·柔）；
            # c_knock_2 在门口说话（平静）；c_knock_0 / c_leave / c_wechat 保持关门；tail 回到门外半开（缝纫机响、木牌靠墙根）
            if label_name == "ink_a3_04_c_knock":
                lw_swap_bg("bg_tailor_outside")
            elif label_name == "ink_a3_04_c_knock_1":
                lw_swap_bg("bg_tailor_halfopen")
                lw_show_sprite("linxiulan soft")
            elif label_name == "ink_a3_04_c_knock_2":
                lw_show_sprite("linxiulan calm")
            elif label_name == "ink_a3_04_c_knock_0":
                lw_swap_bg("bg_tailor_closed_autumn")
                renpy.hide("linxiulan")
            elif label_name in ("ink_a3_04_c_leave", "ink_a3_04_c_wechat"):
                lw_swap_bg("bg_tailor_closed_autumn")
                renpy.hide("linxiulan")
            elif label_name == "ink_a3_04_tail":
                lw_swap_bg("bg_tailor_outside")
                renpy.hide("linxiulan")
            elif label_name == "ink_a3_04_scene_end":
                renpy.hide("linxiulan")

        elif k == "a3_05":
            # 3-05 巡堤：洪闸巷口夜 → 堤上夜 → 回到巷口（D-081：alley 起许野在场，全程随行）
            if label_name == "ink_a3_05_alley":
                lw_show_sprite("xuye calm")
            elif label_name in ("ink_a3_05_on_dike", "ink_a3_05_talk", "ink_a3_05_c_stay",
                                "ink_a3_05_c_silent", "ink_a3_05_after_choice"):
                lw_swap_bg("bg_dike_night")
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a3_05_tail":
                lw_swap_bg("bg_alley_night")
                lw_show_sprite("xuye calm")
            elif label_name == "ink_a3_05_scene_end":
                renpy.hide("xuye")

        elif k == "a3_06":
            # 3-06 水退了：单间八月 → 早市 → 堤上晨景（警戒线已收）→ 白滩涂 → 回早市（D-094）
            if label_name == "ink_a3_06_scene_start":
                lw_swap_bg("bg_room_august")
            elif label_name == "ink_a3_06_street":
                lw_swap_bg("bg_lane_market")
            elif label_name == "ink_a3_06_dike":
                lw_swap_bg("bg_dike_morning_receded")
            elif label_name == "ink_a3_06_flat":
                lw_swap_bg("bg_mudflat_day")
            elif label_name == "ink_a3_06_tail":
                lw_swap_bg("bg_lane_market")

        elif k == "a3_07":
            if label_name == "ink_a3_07_lunch":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_choice":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name in ("ink_a3_07_tail", "ink_a3_07_departure"):
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a3_07_scene_end":
                renpy.hide("shenqing")

        elif k == "a3_08":
            # 3-08 堤上的人：堤上夜（bg_dike_night 初始）；谁在你旁边坐下由 LW_VISUAL_TEXT_CUES 按台词原文显示（D-081）
            if label_name == "ink_a3_08_scene_end":
                for tag in LW_VISUAL_CHAR_TAGS:
                    renpy.hide(tag)

        elif k == "a3_09":
            # 3-09 最低的一格：单间白天 → 傍晚出门 → 堤上·暮
            if label_name in ("ink_a3_09_dike", "ink_a3_09_tail"):
                lw_swap_bg("bg_dike_dusk")

        elif k == "a4_01":
            # 4-01 木牌：单间上午 → 洪闸巷/堤下街 → 裁缝铺门口（卷帘门半拉）→ 进店
            if label_name in ("ink_a4_01_alley", "ink_a4_01_street"):
                lw_swap_bg("bg_street_day")
            elif label_name == "ink_a4_01_shop_door":
                lw_swap_bg("bg_tailor_outside")
            elif label_name == "ink_a4_01_inside":
                lw_swap_bg("bg_tailor_halfopen")
                renpy.show("linxiulan calm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_01_scene_end":
                renpy.hide("linxiulan")

        elif k == "a4_02":
            # 4-02 十点前：b_msg 先到 7 号楼门口（亮灯 + 旅行包，D-081 许野疲惫）→ b_stall 巷口炒粉摊（平静）
            if label_name == "ink_a4_02_b_msg":
                lw_swap_bg("bg_door7_night")
                lw_show_sprite("xuye tired")
            elif label_name == "ink_a4_02_b_stall":
                lw_swap_bg("bg_alley_stall_night")
                lw_show_sprite("xuye calm")
            elif label_name in ("ink_a4_02_n_walk", "ink_a4_02_n_door"):
                renpy.show("xuye calm", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_02_n_back", "ink_a4_02_scene_end"):
                renpy.hide("xuye")

        elif k == "a4_03":
            # 4-03 一床被单：洪闸巷 5 号楼 3 楼单间 / 门口（上午）
            if label_name == "ink_a4_03_c_yes":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_03_c_yes_talk":
                renpy.show("shenqing warm", at_list=[lw_sprite_right])
            elif label_name == "ink_a4_03_c_deflect":
                lw_show_sprite("shenqing firm")
            elif label_name == "ink_a4_03_n_door":
                renpy.show("shenqing worried", at_list=[lw_sprite_right])
            elif label_name in ("ink_a4_03_tail", "ink_a4_03_n_back", "ink_a4_03_scene_end"):
                renpy.hide("shenqing")

        elif k == "a4_04":
            # D-081 表情变体：arrive 平静 → offer 审视 → c_take 温和 → c_think/c_decline 平静
            if label_name in ("ink_a4_04_arrive", "ink_a4_04_c_think", "ink_a4_04_c_decline", "ink_a4_04_n_arrive"):
                lw_show_sprite("linxiulan calm")
            elif label_name == "ink_a4_04_offer":
                lw_show_sprite("linxiulan stern")
            elif label_name == "ink_a4_04_c_take":
                lw_show_sprite("linxiulan soft")
            elif label_name in ("ink_a4_04_tail", "ink_a4_04_n_back", "ink_a4_04_scene_end"):
                renpy.hide("linxiulan")

        elif k == "a4_05":
            # 4-05 入口是巷口桂花的九月末（D-080 起有背景，不再是纸面底）；进入 A/B/C 分支后按地点切入对应背景与立绘。
            if label_name == "ink_a4_05_scene_start":
                lw_swap_bg("bg_alley_autumn")
            elif label_name == "ink_a4_05_a_start":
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

        elif k == "a4_06":
            # 4-06《泥线》：安澜堤十月初水尺与桂花树（D-089 换专属背景 bg_dike_october）；沈禾独自一人，无立绘（D-072）。
            if label_name == "ink_a4_06_scene_start":
                lw_swap_bg("bg_dike_october")
            elif label_name == "ink_a4_06_scene_end":
                renpy.hide("shenqing")
                renpy.hide("xuye")
                renpy.hide("linxiulan")

        elif k == "a4_07":
            # 4-07《后来的事》：按结局切换地点与立绘（D-072；D-081 各结局补上对应表情变体）；结局差异只在文本，不显示评分。
            if label_name in ("ink_a4_07_e_a1", "ink_a4_07_e_a2", "ink_a4_07_e0_a"):
                lw_swap_bg("bg_room_overcast")
                lw_show_sprite("shenqing warm")
            elif label_name in ("ink_a4_07_e_b1", "ink_a4_07_e0_b"):
                lw_swap_bg("bg_alley_stall_night")
                lw_show_sprite("xuye soft")
            elif label_name == "ink_a4_07_e_b2":
                lw_swap_bg("bg_room_winter")
                lw_show_sprite("xuye tired")
            elif label_name in ("ink_a4_07_e_c1", "ink_a4_07_e0_c"):
                lw_swap_bg("bg_tailor_halfempty")
                lw_show_sprite("linxiulan soft")
            elif label_name == "ink_a4_07_e_c2":
                lw_swap_bg("bg_tailor_dryclean")
                lw_show_sprite("linxiulan calm")
            elif label_name == "ink_a4_07_e0_common":
                lw_swap_bg("bg_dike_late_autumn")
                for tag in LW_VISUAL_CHAR_TAGS:
                    renpy.hide(tag)
            elif label_name == "ink_a4_07_scene_end":
                for tag in LW_VISUAL_CHAR_TAGS:
                    renpy.hide(tag)

        elif k == "a4_08":
            # 4-08《水位》：片尾，回到安澜堤秋日傍晚水尺（D-088 换专属背景）；无立绘（D-072）。
            if label_name == "ink_a4_08_scene_start":
                lw_swap_bg("bg_dike_evening")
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
    if lw_visual_text_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(lw_visual_text_callback)