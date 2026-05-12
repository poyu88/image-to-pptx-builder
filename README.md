# Image to PPTX Builder

這是一個 Python 小工具，可以將資料夾中的圖片自動轉成 PowerPoint 簡報。

## Features

功能包含：

- 自動讀取 `images/` 資料夾中的圖片
- 支援 PNG、JPG、JPEG
- 每張圖片自動建立一頁 PPT
- 圖片寬度貼合 PPT 頁面
- 圖片保持原比例
- 圖片水平置中、垂直置中
- 可選擇圖片壓縮大小，例如 500 KB、300 KB
- 壓縮後圖片與原圖暫時放在同一個資料夾
- PPT 建立完成後，自動將原圖與壓縮圖移到 `processed_images/`
- 輸出的 PPTX 檔名格式為：

```text
[適當命名]_yyyymmdd-hhmm.pptx
```

例如：

```text
taipei_marathon_governance_20260513-1430.pptx
```

---

## Workflow

以下是本工具的執行流程圖：

```mermaid
flowchart TD
    A[開始執行 main.py] --> B[讀取 AppConfig 基本設定]
    B --> C{是否使用 --max-kb 參數?}

    C -->|是| D[使用指令列指定的壓縮 KB]
    C -->|否| E[互動式輸入壓縮 KB]

    D --> F[建立本次執行名稱 run_name]
    E --> F

    F --> G[建立 ImageToPPTBuilder]
    G --> H[讀取 images 資料夾]

    H --> I{是否找到 PNG / JPG / JPEG 圖片?}
    I -->|否| Z[結束並顯示錯誤訊息]
    I -->|是| J[依照檔名自然排序圖片]

    J --> K[逐張處理圖片]
    K --> L[讀取圖片長寬]
    L --> M[等比例壓縮圖片到指定 KB 以下]
    M --> N[產生 _compressed.jpg 壓縮圖片]
    N --> O[新增一頁空白 PPT 投影片]
    O --> P[將壓縮圖片貼入 PPT]

    P --> Q[圖片寬度貼合頁面]
    Q --> R[圖片水平置中與垂直置中]
    R --> S{是否還有下一張圖片?}

    S -->|有| K
    S -->|沒有| T[輸出 PPTX 到 output_pptx 資料夾]

    T --> U[建立 processed_images 同名歸檔資料夾]
    U --> V[移動原始圖片與壓縮圖片]
    V --> W[完成]
```

---

## Project Structure

```text
jpeg_to_pptx/
│
├─ main.py
├─ requirements.txt
├─ README.md
├─ .gitignore
│
├─ images/
│   └─ .gitkeep
│
├─ output_pptx/
│   └─ .gitkeep
│
├─ processed_images/
│   └─ .gitkeep
│
└─ src/
   ├─ __init__.py
   ├─ app.py
   ├─ config.py
   ├─ cli_options.py
   ├─ run_context.py
   ├─ image_compressor.py
   └─ ppt_builder.py
```

---

## Setup

### 1. 建立虛擬環境

```bash
python -m venv .venv
```

### 2. 啟動虛擬環境

Windows：

```bash
.venv\Scripts\activate
```

macOS / Linux：

```bash
source .venv/bin/activate
```

### 3. 安裝套件

```bash
pip install -r requirements.txt
```

---

## Usage

先把圖片放到 `images/` 資料夾。

例如：

```text
images/
├─ 投影片1.png
├─ 投影片2.png
├─ 投影片3.jpg
└─ 投影片4.jpeg
```

執行程式：

```bash
python main.py
```

程式會詢問：

```text
請輸入每張圖片壓縮上限 KB，直接 Enter 使用 500 KB：
```

直接按 Enter 會使用預設的 `500 KB`。

也可以輸入其他數字，例如：

```text
300
```

代表每張圖片會壓縮到 `300 KB` 以下。

---

## Command Line Option

你也可以直接在指令中指定壓縮大小。

例如壓縮到 300 KB 以下：

```bash
python main.py --max-kb 300
```

例如壓縮到 200 KB 以下：

```bash
python main.py --max-kb 200
```

這樣就不用互動輸入，程式會直接照你指定的 KB 數壓縮。

---

## Output

PPTX 會輸出到：

```text
output_pptx/
```

例如：

```text
output_pptx/
└─ taipei_marathon_governance_20260513-1430.pptx
```

處理完成的原始圖片與壓縮圖片會被移到：

```text
processed_images/
└─ taipei_marathon_governance_20260513-1430/
   ├─ 投影片1.png
   ├─ 投影片1_compressed.jpg
   ├─ 投影片2.png
   ├─ 投影片2_compressed.jpg
   └─ ...
```

---

## Image Placement Rule

圖片貼到 PPTX 後，會符合以下規則：

- 圖片寬度等於投影片頁面寬度
- 圖片保持原始比例
- 圖片水平置中
- 圖片垂直置中

也就是說，圖片不會被拉扯變形。

---

## Image Compression Rule

程式會先讀取圖片長寬，然後等比例壓縮圖片。

壓縮後的圖片會小於你指定的 KB 數。

例如：

```bash
python main.py --max-kb 500
```

代表每張圖片會壓縮到 `500 KB` 以下。

壓縮後的檔名會自動加上 `_compressed`。

例如：

```text
投影片1.png
```

會產生：

```text
投影片1_compressed.jpg
```

---

## Configuration

可以在 `src/config.py` 修改基本設定。

例如：

```python
base_filename = "taipei_marathon_governance"
default_max_kb = 500
slide_width = 13.333
slide_height = 7.5
```

預設投影片大小是 16:9 寬螢幕。

---

## GitHub Notes

`.gitignore` 已經設定：

- 不上傳 `.venv/`
- 不上傳 `images/` 裡的圖片
- 不上傳產出的 PPTX
- 不上傳已處理的圖片
- 保留空資料夾結構

以下資料夾會透過 `.gitkeep` 保留：

```text
images/
output_pptx/
processed_images/
```

---

## Requirements

請確認 `requirements.txt` 至少包含：

```text
python-pptx
Pillow
```

---

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

或直接指定壓縮大小：

```bash
python main.py --max-kb 300
```

---

## License

This project is for personal and educational use.