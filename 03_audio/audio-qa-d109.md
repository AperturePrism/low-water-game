# D-109 语音 QA（台词精修第三轮 · 5 条重生成）

- 日期：2026-12-23
- 范围：D-109 重写的 5 条受保护语音台词（林秀兰 2 / 沈青 2 / 许野 1）
- 方法：旧 MP3 备份后上传作同角色音色参考 → `audio_to_audio_plus` 生成新 WAV → `ffmpeg -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k` → 实测 `ebur128` 响度 / 真峰值，按“有效响度 ≈ −17 LUFS、有效峰值 ≤ −0.5 dBFS”写入 `LW_AUDIO_MIX_DB`。
- 边界：只验证下载、转码、时长、响度 / 峰值与引擎接入；**未做人工听审**（听审仍随 V-04 / 人工听审挂起）。

| 文件 | NA | 文本摘要 | 时长 s | 大小 B | SHA-256 | 原始 I / TP（LUFS / dBFS） | 混音增益 dB | 有效 I / TP | 生成 URL |
|---|---|---|---:|---:|---|---|---|---:|---|
| `v_lin_a206_later.mp3` | NA-276 | 2-06「衣裳破了就补。」 | 4.715 | 57,409 | `3eece47e0815750f0f5b8080268b5d5927186f8a1ccbf2423e472f0742b62950` | −14.8 / −0.2 | −2.2 | −17.0 / −2.4 | https://aka.doubaocdn.com/s/IUJeo2TDZi |
| `v_lin_a304_doorwatch.mp3` | NA-355 | 3-04「不用你替我看门。」 | 10.403 | 125,746 | `3862c360371068363e4f4eb48d01091eaf476148db435344ff66935ee1cbc614` | −15.8 / +1.1 | −1.6 | −17.4 / −0.5 | https://aka.doubaocdn.com/s/dF4aYsCcFR |
| `v_shen_a307_dunno.mp3` | NA-285 | 3-07「这一层，姐没想到。」 | 8.820 | 106,624 | `d5f382259e83abf00d22bd97f327c2c43d67e311285da3377f43a8a02529d390` | −15.8 / −0.3 | −1.2 | −17.0 / −1.5 | https://aka.doubaocdn.com/s/iy98xXpT8u |
| `v_xu_a402_always.mp3` | NA-309 | 4-02「隔三天五天，都没事。」 | 6.805 | 82,487 | `58be29e8b1660a5e32ef3f97ff853f5473b89dbc0121b983207d7a4457705190` | −15.9 / +1.0 | −1.5 | −17.4 / −0.5 | https://aka.doubaocdn.com/s/iYfcBKwEp1 |
| `v_shen_a403_nosheet.mp3` | NA-306 | 4-03「哪天你想贴了，跟姐说。」 | 8.438 | 102,236 | `f65c199dd76b9a33761ea11e6b224b595966ed5e60e5edabe6d9664f72992347` | −16.9 / +0.6 | −1.1 | −18.0 / −0.5 | https://aka.doubaocdn.com/s/HVIeatGiW0 |

- 备份与源文件：旧 MP3 位于 `~/LowWaterAssets/audio_src/asset-pack-v20/old_mp3/`，新 WAV 位于 `~/LowWaterAssets/audio_src/asset-pack-v20/gen_wav/`。
- 接入：`audio_layers.rpy` 中 5 条 `LW_VOICE_TEXT_CUES` 原文键同步新句，`LW_AUDIO_MIX_DB` 同步新增益；`testcases.rpy` 中 `v_shen_a403_nosheet` 混音断言 −1.9 → −1.1 dB。
- 结论：5/5 文件可解码、时长与响度 / 峰值符合口径，有效响度 −18.0 ～ −17.0 LUFS、有效峰值 ≤ −0.5 dBFS；全量 84/84 自动化用例通过。人工听审待后续人工阶段补做。