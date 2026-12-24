# Changelog / 更新日誌

## v1.2.1 (2026-12-24)
- **考卷補漏（`verify_intro_outro.py`）**：新增音訊 `aac` 編碼檢查、`>= 24fps` 影格率檢查，以及 `--tts-dur` 參數強制驗證 `video_dur >= tts_dur + 0.6s`。

## v1.2.0 (2026-12-21)
- 固化圖文一體化與銳利小字規範：片頭／片尾採用 AI 3D 主標視覺＋向量銳利小字膠囊／CTA 合成，防止 AI 生成小字模糊或簡體筆畫殘留。
- 強化配音不截斷鐵律：`video_dur >= audio_dur + 0.6s`，預設優先採用清亮台灣女主持聲音 `zh-TW-HsiaoChenNeural`。
- 修改任何片頭或片尾後，強制重新拼接所有橫式正片並抽幀目視檢查，確認無字卡重疊或錯別字。

所有關於 `intro-outro-master` 的重要變更與模板優化皆記錄於此。

---

## [v1.1.1] - 2026-12-15

### Fixed
- **配音完整度鐵律**：Step 4 `--max-dur` 放寬至 `15.0`，並強制卡片總時長設為 `max(base_visual_dur, tts_dur + 0.5)`，嚴禁寫死 `8.0s`／`8.4s` 上限或使用 `-shortest` 截斷講者旁白。

---

## [v1.1.0] - 2026-12-06

### Changed & Upgraded（自然類神經人聲配音鐵律）
- **禁用呆板 SAPI 作為最終交付**：嚴禁在 `edge-tts` 失敗後直接以機械感極重的 Windows `System.Speech.Synthesis` (SAPI) 交差。
- **首選本機 `GPT-SoVITS v2ProPlus` 原聲克隆**：從講者課程乾淨片段擷取 5–8 秒參考音檔，以純中文讀音腳本（`text_lang: "zh"`）合成自然流暢的講者本人語調配音，次選 AI Studio Gemini TTS 或 `edge-tts`。

---

## [v1.0.0] - 2026-12-03

### Added
- **TTS 配音雙重備援機制**：針對 `edge-tts` WebSocket 限流斷線風險，加入退避重試與 Windows 本地 `System.Speech` 備援，並鎖死 `video_track_timescale 15360` 確保無縫拼接。
- **確定性驗證閘門 (`scripts/verify_intro_outro.py`)**：導入 SpaceX `pstack` 驗證優先原則，以腳本強制檢查解析度、`yuv420p`、`48000 Hz` 立體聲 AAC 音軌與黃金時長區間，並自動抽取三張關鍵影格截圖供視覺驗收。
- **初版發佈 `SKILL.md`**：整合 Remotion (`remotion-dev/skills`、`Remocn`、`claude-remotion-skill`、`remotion-templates`) 與 HTML5 + GSAP (`HyperFrames`) 雙引擎架構。
- **視覺美學與節奏鐵律**：確立黃金時長（3–5.5s 片頭）、物理曲線 (`spring()` / `expo.out`)、錯峰進場 (`Stagger`) 與台灣繁體字型／安全邊界規範。
- **五大片頭／片尾模板藍圖**：收錄電影感標題、快節奏動態字卡、多講者章節卡、科技毛玻璃與 CTA 片尾架構。
- **Windows 防錯與 `tw-ai-video-editor` 串接規範**：強制純英文 `work/` 路徑運算、標準化 `yuv420p` 與 `48000 Hz` 立體聲 AAC 音軌補齊，並加入出片抽幀視覺驗收步驟。
- **完整發佈文件**：建立 `README.md`、`CHANGELOG.md`、`LICENSE` (MIT)，並同步登錄至 `skills/LIST.md`。
