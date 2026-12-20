// ===========================================
// file: globals.ink —— 《低水位》正式脚本全局变量
// 口径：00_docs/mechanism-spec.md §9（变量命名以机制规格为准：exposure_A/B/C、accuracy_A/B/C）
// 说明：仅声明，不赋值逻辑；每个场景文件以 INCLUDE ../globals.ink 引用。
//       玩家永远看不到任何数值；变量只决定选项是否出现、台词变体与叙述细节。
// ===========================================

VAR maintenance = 2          // 维持成本 0–5（初始 2）
VAR exposure_A = 0           // 对姐姐（A）的暴露节奏 0–3
VAR exposure_B = 0           // 对许野（B）的暴露节奏 0–3
VAR exposure_C = 0           // 对林秀兰（C）的暴露节奏 0–3
VAR accuracy_A = 0           // 姐姐（A）的理解质量 0–2
VAR accuracy_B = 0           // 许野（B）的理解质量 0–2
VAR accuracy_C = 0           // 林秀兰（C）的理解质量 0–2
VAR weight_A = 0             // A 线关系权重 0–8
VAR weight_B = 0             // B 线关系权重 0–8
VAR weight_C = 0             // C 线关系权重 0–8
VAR w1_pick = ""             // 2-09 W-1 所选的线（"A"/"B"/"C"/空 = 谁也没选）；供 3-09 ④ 平局回退，玩家不可见
VAR main_line = ""           // 3-09 结束时锁定的主线（"A"/"B"/"C"）；第四幕分流用，玩家不可见（D-062）
VAR place = 0                // 位置感 0–2
VAR flag_faked_ticks = false     // 是否提前打过勾（2-01 / 2-05 触发）
VAR flag_sank = false            // 是否在 B 线“沉”过一次（3-03）
VAR flag_cwc02_played = false    // CW-02 是否播放过原文（不影响任何结算）
VAR flag_a1_hesitated = false    // A-1 是否以“嗯”含糊过去（2-01 姐姐会再提一次）
VAR flag_c3_took = false         // C-3 是否在 4-04 选择“我接。一周来三天行吗？”（E-C1 条件；D-069）
VAR flag_a3_open = false         // 4-03 是否选择“把门打开。进来坐会儿吧。不过今天别收我屋子。”（E-A1 / 4-05 入口；D-071）
VAR flag_b2_pact = false         // 4-02 是否选择“每天十点前发个‘在’字。”（E-B1 / 4-05 入口；D-071）
VAR flag_e0_happened = false     // 4-05 是否发生“被准确接住”（E-0 触发，隐藏；D-071）
VAR e0_tail = ""                 // 4-05 结算变体："A"/"B"/"C" 接住版；"X" 没有发生（供 4-06 / 4-07 使用；隐藏）
VAR ending_id = ""               // 4-07 结算的结局 ID："E-A1"/"E-A2"/"E-B1"/"E-B2"/"E-C1"/"E-C2"/"E-0"（供结局卡 / 4-08 使用；隐藏；D-072）
VAR ending_tail = ""             // E-0 的尾版："A"/"B"/"C"；其余结局为空（隐藏；D-072）
// ---- D-045 试点：「此刻手记」（非数值文本；不参与任何判定 / 门槛 / 结局） ----
// 词条由场景在剧情节点显式写入（只写身体感、当天处境、嘴边的话），每场 ≤5 行、每行 ≤12 字；
// note_self 由玩家在「此刻」便签底部自述（三个词卡或自由写 ≤12 字），只影响极少量旁白引用。
VAR note_1 = ""                  // 此刻手记 · 第 1 行（空 = 不显示）
VAR note_2 = ""
VAR note_3 = ""
VAR note_4 = ""
VAR note_5 = ""
VAR note_self = ""               // 玩家自述（「我现在……」）；不参与任何判定