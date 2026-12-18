# GENERATED FROM 01_narrative/ink/prototype/cw02-stub.ink sha256=b8fa818341e8010bec792f87a3a3434a8d1b7277bec59a390ec54466eb185026 — 勿手改本文件；改 ink 后运行 04_engine/tools/ink_build.mjs 重新生成

label ink_cw02_stub_cw02_start:
    call cw_segment_begin("02") from _lw_cw_cw02_stub_cw02_start_1
    if _cw_decision == "skip_summary":
        jump ink_cw02_stub_cw02_start_cw1_sum
    if _cw_decision == "skip_no_summary":
        jump ink_cw02_stub_cw02_start_cw1_end
    "【原型占位·原文路径】这一段只会在你选择「播放这段」时出现。它只是占位文字，不含任何方法、过程或细节。"
    jump ink_cw02_stub_cw02_start_cw1_end
label ink_cw02_stub_cw02_start_cw1_sum:
    "（摘要）那一晚你在堤上坐了很久。后来有人来了。"
label ink_cw02_stub_cw02_start_cw1_end:
    "【汇合】无论刚才走了哪一条路径，你都会看到这同一句话，并带着完全相同的状态继续。"
    $ inkv_cw02_demo_seen = inkv_cw02_demo_seen + 1
    jump ink_cw02_stub_end

label ink_cw02_stub_end:
    return

label ink_cw02_stub_entry:
    jump ink_cw02_stub_cw02_start
