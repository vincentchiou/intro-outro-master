---
name: intro-outro-master
version: 1.0.0
description: >-
  吸睛影片片頭片尾動畫設計大師（Video Intro/Outro & Motion Graphics Master）。整合 Remotion (React + Spring 物理動效)、HyperFrames/HTML5+GSAP 網頁級特效、品牌片頭規範與研習章節卡模板。當使用者需要設計或製作吸睛的影片片頭 (Intro)、片尾 (Outro)、講者章節轉場卡 (Chapter Card)、Logo 動態進場、動態字卡 (Kinetic Typography)，或需要產出可無縫銜接 tw-ai-video-editor 的 intro.mp4 / outro.mp4 時使用。
---

# 🎬 Intro-Outro-Master：吸睛影片片頭／片尾動畫設計大師

本技能整合了 **Remotion 官方動效規範 (`remotion-dev/skills`)**、**元件化分鏡庫 (`Remocn` / `remotion-templates`)**、**品牌片頭節奏 (`claude-remotion-skill`)** 與 **HTML5 + GSAP 網頁級渲染 (`HyperFrames`)** 之精華，專為打造高質感、零俗氣、節奏緊湊的 16:9 / 9:16 動態片頭、章節過場卡與片尾 CTA 而生，並能直接無縫串接 `tw-ai-video-editor` 進行主片縫合。

---

## 1. 觸發條件 (Triggers)

當使用者提出以下需求時自動啟用：
- 「幫我做一個吸睛的影片片頭／片尾」、「製作頻道 Intro / Outro」
- 「設計講者介紹卡／章節轉場卡 (Chapter Card)」
- 「幫我的 Logo 做動態進場動畫」、「做動態文字開場 (Kinetic Typography)」
- 「產出可以給 tw-ai-video-editor 縫合的 `intro.mp4` / `outro.mp4`」

---

## 2. 視覺美學與節奏鐵律 (Design & Pacing Iron Rules)

1. **黃金時長控制（防觀眾跳出）**：
   - **主片頭 (Intro)**：`3.0 – 5.5 秒`（最多不超過 7 秒），前 0.5 秒必須有視覺焦點動起來。
   - **章節／講者過場卡 (Chapter Card)**：`2.0 – 3.5 秒`。
   - **片尾號召 (Outro / CTA)**：`5.0 – 8.0 秒`（預留訂閱、掃碼或下集預告的視覺停留時間）。
2. **物理曲線鐵律（嚴禁生硬線性移動）**：
   - 所有位移、縮放、旋轉**嚴禁**使用 `linear` 等速補間。
   - **Remotion**：一律使用 `spring({ frame, fps, config: { damping: 12~16, stiffness: 120~180, mass: 0.6 } })` 或 `Easing.bezier(0.16, 1, 0.3, 1)`（Expo Out）。
   - **GSAP**：一律使用 `power4.out`、`expo.out` 或 `back.out(1.4)`。
   - **錯峰進場 (Stagger)**：主標、副標、裝飾線條與卡片之間必須錯開 `4–8 frames`（約 `0.15s`）進場，創造層次感。
3. **高質感配色與排版（Anti-Slop Policy）**：
   - **拒絕廉價霓虹漸層與過度發光**：採用「深色高級感（如 `#090D16` 深空藍黑 + 單一高飽和品牌點綴色）」或「極簡瑞士雜誌風（純白／米白 `#F8FAFC` + 高對比深墨黑 `#0F172A`）」。
   - **台灣繁體字型鎖定**：繁中主標優先使用 `Noto Sans TC`（700/900 粗體）或 `Microsoft JhengHei`，搭配英數幾何字型（`Inter` / `Space Grotesk`），字距（`letter-spacing`）微調至 `0.02em–0.06em` 提升高級感。
   - **安全邊界 (Safe Zone)**：16:9 保留至少 `8%` 邊距；9:16 短影音避開底部 `20%` 與右側 `15%` 平台介面遮擋區。
4. **音畫規格標準化（無縫對接 `tw-ai-video-editor`）**：
   - 輸出格式嚴格鎖定：`1920x1080`（或直式 `1080x1920`）、`30fps`（或匹配主片 FPS）、`yuv420p`、音訊 `AAC 48000 Hz 立體聲`（即便無背景音也**必須包含靜音音軌 `anullsrc`**，否則後續 FFmpeg `concat` 會失敗或音畫不同步）。

---

## 3. 雙引擎智慧路由 (Engine Selection Matrix)

依任務特性與本機環境，自動選擇最適合的渲染引擎：

| 引擎 | 適用場景 | 核心優勢 | 輸出方式 |
| :--- | :--- | :--- | :--- |
| **Engine A：Remotion (React + TypeScript)** *(首選)* | 品牌片頭、科技感毛玻璃卡片、多講者章節卡、數據／倒數開場、CTA 片尾 | 幀級精準 (`useCurrentFrame`)、`spring()` 物理曲線極致絲滑、支援動態參數批量渲染多種講者姓名 | `npx remotion render`，需要時用 FFmpeg 整理串流規格 |
| **Engine B：HTML5 + CSS + GSAP (HyperFrames 思維)** | 極致華麗的網頁級特效（SVG 路徑描邊、玻璃光暈掃過、粒子／網格背景、複雜文字遮罩） | 免 React 繁瑣設定，AI 撰寫 CSS/GSAP 表現力極強，視覺天花板最高 | Headless Chrome / Playwright 逐幀擷取或錄製 + FFmpeg 轉碼 |
| **Engine C：FFmpeg / Python Pillow** *(極速後備)* | 已有現成靜態主視覺海報圖，只需加上緩慢推鏡 (Ken Burns)、動態標題字卡與淡入淡出 | 零 Node.js 依賴，數秒內直接出片 | `ffmpeg -filter_complex` (`zoompan` / `drawtext`) |

---

## 4. 五大吸睛片頭／片尾模板藍圖 (Archetypes)

設計時直接從以下五種經過實戰驗證的高轉化架構挑選或混搭：

1. **Cinematic Title Intro（電影感標題＋動態底線展開）**
   - **結構**：微暗動態網格／光斑背景 ➔ 細線從中心向兩側展開（`scaleX: 0 -> 1`）➔ 主標題從遮罩下方 `translateY(100%) -> 0` 彈出 ➔ 副標題淡入 ➔ 整體微幅推鏡 (`scale: 1 -> 1.04`)。
   - **適用**：研習總片頭、深度訪談、課程開場。
2. **Kinetic Typography（快節奏動態字卡／金句炸場）**
   - **結構**：高對比色塊快速切換（每 `0.6–1.0s` 一組關鍵詞），搭配字體縮放撞擊與背景色反轉（黑底白字 ↔ 點綴色底黑字）。
   - **適用**：Shorts / Reels / 精華短片前 3 秒抓眼球開場。
3. **Chapter / Speaker Card（研習多講者章節過場卡）**
   - **結構**：左側大號章節數字（如 `01`）垂直滑入 + 垂直分隔線生長 + 右側講者姓名／職稱／講題卡片交錯彈出，右上角帶單位 Logo。
   - **適用**：多講者研習拆條時，置於每位講者影片開頭（可程式化傳入 `props` 一次產出多支）。
4. **Tech Bento / Glassmorphism（現代科技毛玻璃片頭）**
   - **結構**：深色背景搭配極細邊框 (`1px solid rgba(255,255,255,0.12)`) 的半透明毛玻璃卡片，帶有一道高光掃過（Shimmer Sweep），適合呈現講師頭像、主題標籤與日期。
5. **CTA & Credits Outro（動態片尾號召）**
   - **結構**：左側顯示「感謝觀看／下期預告」預留框（16:9 視窗框），右側呈現單位 Logo、QR Code 彈出動畫與訂閱按鈕脈衝動效。

---

## 5. 標準執行管線 (Execution Workflow)

### Step 1：需求對齊與腳本分鏡（不囉唆，直接定案）
快速確認以下 4 項核心資訊（若使用者未指定，依主片主題自動給出最佳專業預設）：
- **比例與規格**：`16:9 (1920x1080)` 或 `9:16 (1080x1920)`、FPS（預設 `30fps`）。
- **片頭／片尾類型與時長**：如「4 秒科技感研習片頭」＋「6 秒片尾」。
- **文案與素材**：主標題、副標題、講者姓名／單位、是否有現成 Logo 圖檔（PNG 透明背景佳）。
- **風格色系**：如「教育科技深藍」、「溫暖人文米白」、「極簡蘋果黑」。

### Step 2：Windows 安全工作區建置
- **純英文路徑鐵律**：所有專案與渲染運算一律在工作區下的純英文資料夾進行（例如 `work/intro_studio/`），**嚴禁**在含中文或空白的資料夾路徑下執行 Remotion / FFmpeg 渲染，以免發生編碼或字型讀取錯誤。
- 檢查環境：確認 `node -v`、`ffmpeg -version` 是否可用；若使用 Remotion 且尚未初始化專案，建立輕量專案並安裝必要套件。

### Step 3：撰寫動畫組件與渲染（強制自然類神經人聲配音）
- 將背景動畫、文字遮罩、Logo 彈跳與裝飾線條拆分為乾淨組件，嚴格套用 `spring()` 或 `cubic-bezier` 曲線與 `stagger` 延遲。
- **自然類神經語音鐵律（禁用呆板 SAPI 作為最終交付）**：
  1. **首選本機 `GPT-SoVITS v2ProPlus` 原聲克隆**：從講者課程音軌擷取 5–8 秒乾淨人聲作為參考音檔，以 `text_lang: "zh"` 純中文讀音腳本合成講者本人自然語調的片頭／章節／片尾配音（畫面視覺仍維持中英混排專業標題）。
  2. **次選 AI Studio Gemini TTS / `edge-tts`**：若環境具 `GEMINI_API_KEY` 或網路暢通之 `edge-tts` 神經語音，可作為高品質替代方案。
  3. **禁止機械音妥協**：**嚴禁**在神經語音失敗時悄悄 fallback 成呆板生硬的 Windows `System.Speech.Synthesis` (SAPI) 並直接交付成品；若所有神經語音皆不可用，應暫停向使用者回報或索取 API Key。
- **補齊標準音軌／格式**：渲染後以 FFmpeg 確保帶有 `48000 Hz` 立體聲 AAC 音軌（無配音則用 `anullsrc`），並標準化畫素格式 `-pix_fmt yuv420p` 與統一 `video_track_timescale 15360`。
- 若需重新編碼且有 Intel 內顯，可先以 `ffmpeg -nostdin -hide_banner -v error -f lavfi -i testsrc2=size=1920x1080:rate=30 -frames:v 12 -c:v h264_qsv -preset medium -global_quality 20 -pix_fmt nv12 -f null -` 試編碼。成功則用相同 QSV 參數輸出，失敗則用 `libx264`。QSV 的輸入像素格式為 `nv12`，用 `ffprobe` 確認成品呈現 `yuv420p`。串接正片前，比對視訊編碼、解析度、幀率、時間基準及音訊編碼、取樣率、聲道數。串流已符合規格時可直接複製。
- 輸出至純英文目標路徑 `work/intro.mp4`、`work/outro.mp4`（或 `work/chapter_01.mp4`）。

### Step 4：確定性閘門與抽幀視覺驗收（必做防錯）
渲染完成後，**必須**先執行確定性驗證腳本強制檢核串流與音軌規格（含抽幀）：
```bash
python "<skill_dir>/scripts/verify_intro_outro.py" "work/intro.mp4" --min-dur 2.5 --max-dur 15.0 --preview-dir "work/preview_frames"
```
> **配音完整度鐵律**：若有旁白配音（`tts/*.wav`），卡片總時長必須設為 `max(base_visual_dur, tts_dur + 0.5)`，嚴禁寫死 `8.0s`／`8.4s` 上限或用 `-shortest` 截斷講者語音。
腳本回傳 `VERIFICATION PASSED` 後，再以 `read_file` 實圖檢視 `work/preview_frames/` 截圖：
- [ ] 無黑屏、無首幀空白、文字無重疊或溢出安全邊界。
- [ ] 繁體中文字型正常渲染，無預設細明體或豆腐字。
- [ ] `48000 Hz stereo` 音軌與 `yuv420p` 已通過程式鎖死驗證。

### Step 5：安全交付與串接
- 透過 Python `shutil.copy2()` 將成品複製到 `output/` 並命名為使用者指定的繁體中文檔名（如需要），同時保留 `work/intro.mp4` / `work/outro.mp4` 以便 **`tw-ai-video-editor` Stage 5** 直接縫合。
