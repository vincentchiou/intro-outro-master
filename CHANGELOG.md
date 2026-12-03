# Changelog / 更新日誌

所有關於 `intro-outro-master` 的重要變更與模板優化皆記錄於此。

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
