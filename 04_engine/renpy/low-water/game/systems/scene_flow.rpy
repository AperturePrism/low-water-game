# 《低水位》场景注册表与场景门（Phase 7 原型）
# 场景元数据由 ink 场景头（# cw:XX）与 00_docs/content-warning-plan.md 对应而来。

define LW_SCENES = {
    "1-03": {
        "title": "1-03 九点四十",
        "cw": ["01", "04"],
        "entry": "ink_sample_scene_entry",
        "summary": "姐姐在九点四十打来电话，问晚饭吃没吃，说起周六去她家吃饭。挂了电话，屋子重新暗下来。",
    },
    "cw02-demo": {
        "title": "CW-02 演示占位段落（原型专用，非正式剧本）",
        "cw": ["02"],
        "entry": "ink_cw02_stub_entry",
        "summary": "那一晚你在堤上坐了很久。后来有人来了。",
    },
}


# 1-03《九点四十》—— CW-04 可跳过场景（模板 A：提示但不强制跳过）
label lw_play_scene_103:

    if persistent.lw_cw04_mode == "skip_no_summary":
        return

    if persistent.lw_cw04_mode == "skip_summary":
        call screen lw_skipped_note(LW_SCENES["1-03"]["summary"])
        return

    # 默认：播放；若开启提示卡则先显示模板 A
    if persistent.lw_prompt_cards:
        call screen lw_scene_prompt_103
        $ _cw_decision = _return
    else:
        $ _cw_decision = "play"

    if _cw_decision == "play":
        # D-080：1-03 示例场景接入背景（洪闸巷 5 号楼单间·夜）
        $ lw_apply_scene_visual("s_1_03")
        call ink_sample_scene_entry from _lw_call_103
    else:
        call screen lw_skipped_note(LW_SCENES["1-03"]["summary"])

    return


# CW-02 演示占位段落 —— 模板 B（默认跳过并显示摘要）
label lw_play_cw02_demo:

    call screen lw_scene_prompt_cw02
    $ _cw_decision = _return
    # D-080：CW-02 演示段落接入背景（安澜堤·夜）
    $ lw_apply_scene_visual("s_cw02")
    call ink_cw02_stub_entry from _lw_call_cw02
    return