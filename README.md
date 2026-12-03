# 🎬 intro-outro-master

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-brightgreen.svg)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Remotion%20%7C%20GSAP-orange.svg)]()

> **吸睛影片片頭／片尾動畫設計大師（Agent Skill for Antigravity & Claude Code）**  
> 整合 **Remotion (`spring()` 物理動效)**、**HTML5 + GSAP 網頁級特效**、**品牌片頭節奏規範** 與 **多講者章節轉場卡模板**，專為打造高質感、零俗氣的 16:9 / 9:16 動態片頭與片尾而生，並可無縫串接 [`tw-ai-video-editor`](https://github.com/vincentchiou/tw-ai-video-editor) 自動縫合至主片。

---

## ✨ 核心特色

- 🚀 **雙引擎智慧路由**：
  - **Engine A｜Remotion (React + TypeScript)**：幀級精準動畫、`spring()` 物理彈簧曲線與 `Stagger` 錯峰進場，支援透過 `props` 批量渲染不同講者的章節卡。
  - **Engine B｜HTML5 + CSS + GSAP (HyperFrames 思維)**：專攻 SVG 路徑描邊、毛玻璃掃光與動態粒子／網格背景等網頁級華麗特效。
  - **Engine C｜FFmpeg / Python 後備**：無 Node.js 環境時亦可極速合成推鏡與動態字卡。
- 🎨 **美學與節奏鐵律 (Anti-Slop Policy)**：
  - 鎖定黃金時長（片頭 `3–5.5s`、章節卡 `2–3.5s`、片尾 CTA `5–8s`），嚴禁生硬線性位移。
  - 內建台灣繁體字型鎖定（`Noto Sans TC` / `Microsoft JhengHei`）與 16:9 / 9:16 安全邊界規範。
- 🧩 **五大高轉化模板藍圖**：
  1. `Cinematic Title Intro`（電影感標題＋動態底線展開）
  2. `Kinetic Typography`（快節奏動態字卡／金句炸場）
  3. `Chapter / Speaker Card`（研習多講者章節過場卡）
  4. `Tech Bento / Glassmorphism`（現代科技毛玻璃品牌片頭）
  5. `CTA & Credits Outro`（動態片尾號召／QR Code 彈出）
- 🔗 **無縫串接 `tw-ai-video-editor`**：強制於純英文 `work/` 路徑運算避開 Windows 中文路徑錯誤，輸出標準 `1920x1080`、`yuv420p`、`48000 Hz` 立體聲 AAC（自動補齊靜音軌避免 `concat` 失敗），並在出片後自動抽幀截圖驗收。

---

## 📦 安裝方式 (Installation)

將本專案複製到你的 Agent Skills 目錄即可自動啟用：

### Antigravity
```bash
git clone https://github.com/vincentchiou/intro-outro-master.git C:\Users\%USERNAME%\.gemini\config\skills\intro-outro-master
```

### Claude Code
```bash
git clone https://github.com/vincentchiou/intro-outro-master.git ~/.claude/skills/intro-outro-master
```

---

## 🛠️ 環境需求

- **Node.js 18+**（使用 Remotion / GSAP 引擎時）
- **FFmpeg / FFprobe**（音畫標準化、靜音軌補齊與抽幀視覺驗收）
- **Python 3.10+**（選配，用於檔案安全搬移與後備合成）

---

## 🚀 使用方式

在支援 Agent Skills 的環境中直接下達自然語言指令：

```text
/intro-outro-master 幫我做一個 4 秒科技深藍風格的研習片頭「AI 融入教學實務工作坊」，以及 6 秒帶 QR Code 的片尾，輸出到 work/intro.mp4 和 work/outro.mp4。
```

詳細規範、模板藍圖與執行管線請參閱 [SKILL.md](SKILL.md)。

---

## 📄 授權條款

採用 [MIT License](LICENSE) 開源釋出。
