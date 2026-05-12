# Image to PPTX Builder

這是一個 Python 小工具，可以將資料夾中的圖片自動轉成 PowerPoint 簡報。

本工具適合用來快速整理簡報圖片、投影片截圖、設計稿、活動圖卡，並自動產生 PPTX 檔案。

---

## Features

功能包含：

- 自動讀取指定資料夾中的圖片
- 支援 PNG、JPG、JPEG
- 每張圖片自動建立一頁 PPT
- 圖片寬度貼合 PPT 頁面
- 圖片保持原比例，不變形
- 圖片水平置中、垂直置中
- 可選擇圖片壓縮大小，例如 500 KB、300 KB
- 可自訂圖片來源資料夾
- 可自訂輸出 PPTX 的基礎檔名
- 壓縮後圖片與原圖暫時放在同一個資料夾
- PPT 建立完成後，自動將原圖與壓縮圖移到 `processed_images/`
- 執行完成後顯示壓縮前後大小報告
- 輸出的 PPTX 檔名格式為：

```text
[自訂檔名]_yyyymmdd-hhmm.pptx
```

例如：

```text
taipei_marathon_20260513-1430.pptx
```

---

## Workflow

以下是本工具的執行流程圖：

```mermaid
flowchart TD
    A[開始執行 main.py] --> B[讀取 AppConfig 基本設定]
    B --> C[讀取 CLI 參數]

    C --> D{是否使用 --max-kb?}
    D -->|是| E[使用指定壓縮 KB]
    D -->|否| F[互動式輸入壓縮 KB]

    C --> G{是否使用 --input?}
    G -->|是| H[使用指定圖片來源資料夾]
    G -->|否| I[使用預設 images 資料夾]

    C --> J{是否使用 --name?}
    J -->|是| K[使用指定輸出基礎檔名]
    J -->|否| L[使用預設 base_filename]

    E --> M[建立本次執行名稱 run_name]
    F --> M
    H --> M
    I --> M
    K --> M
    L --> M

    M --> N[建立 ImageToPPTBuilder]
    N --> O[讀取圖片來源資料夾]

    O --> P{是否找到 PNG / JPG / JPEG 圖片?}
    P -->|否| Z[結束並顯示錯誤訊息]
    P -->|是| Q[依照檔名自然排序圖片]

    Q --> R[逐張處理圖片]
    R --> S[讀取圖片長寬與原始檔案大小]
    S --> T[等比例壓縮圖片到指定 KB 以下]
    T --> U[產生 _compressed.jpg 壓縮圖片]
    U --> V[記錄壓縮前後大小]
    V --> W[新增一頁空白 PPT 投影片]
    W --> X[將壓縮圖片貼入 PPT]

    X --> Y[圖片寬度貼合頁面]
    Y --> AA[圖片水平置中與垂直置中]
    AA --> AB{是否還有下一張圖片?}

    AB -->|有| R
    AB -->|沒有| AC[輸出 PPTX 到 output_pptx 資料夾]

    AC --> AD[建立 processed_images 同名歸檔資料夾]
    AD --> AE[移動原始圖片與壓縮圖片]
    AE --> AF[顯示壓縮報告]
    AF --> AG[完成]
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
   ├─ ppt_builder.py
   └─ report_printer.py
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

## Command Line Options

### 1. 指定壓縮大小

例如壓縮到 300 KB 以下：

```bash
python main.py --max-kb 300
```

例如壓縮到 200 KB 以下：

```bash
python main.py --max-kb 200
```

---

### 2. 指定圖片來源資料夾

如果你的圖片不在 `images/`，而是在 `images_marathon/`：

```bash
python main.py --input images_marathon
```

資料夾結構範例：

```text
jpeg_to_pptx/
├─ images_marathon/
│  ├─ slide1.png
│  ├─ slide2.png
│  └─ slide3.jpg
```

---

### 3. 指定輸出 PPTX 基礎檔名

```bash
python main.py --name taipei_marathon
```

輸出檔名會變成：

```text
taipei_marathon_yyyymmdd-hhmm.pptx
```

例如：

```text
taipei_marathon_20260513-1430.pptx
```

---

### 4. 三個參數一起使用

```bash
python main.py --input images_marathon --name taipei_marathon --max-kb 300
```

意思是：

```text
從 images_marathon 資料夾讀取圖片
每張圖片壓縮到 300 KB 以下
輸出 PPTX 檔名使用 taipei_marathon_日期時間.pptx
```

---

## Output

PPTX 會輸出到：

```text
output_pptx/
```

例如：

```text
output_pptx/
└─ taipei_marathon_20260513-1430.pptx
```

處理完成的原始圖片與壓縮圖片會被移到：

```text
processed_images/
└─ taipei_marathon_20260513-1430/
   ├─ 投影片1.png
   ├─ 投影片1_compressed.jpg
   ├─ 投影片2.png
   ├─ 投影片2_compressed.jpg
   └─ ...
```

---

## Compression Report

執行完成後，程式會顯示壓縮報告。

範例：

```text
========== 壓縮報告 ==========
處理圖片數量：12 張
原始總大小：24800.5 KB
壓縮後總大小：5120.3 KB
節省大小：19680.2 KB
壓縮比例：79.4%
==============================
```

這可以幫助你確認圖片是否真的有被壓縮，以及 PPTX 檔案是否會比較小。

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
image_folder = "images"
output_folder = "output_pptx"
processed_root_folder = "processed_images"
base_filename = "taipei_marathon_governance"
default_max_kb = 500
slide_width = 13.333
slide_height = 7.5
```

預設投影片大小是 16:9 寬螢幕。

---

## Requirements

請確認 `requirements.txt` 至少包含：

```text
python-pptx
Pillow
```

---

## GitHub Notes

`.gitignore` 建議排除以下內容：

- `.venv/`
- `images/` 裡的圖片
- `output_pptx/` 裡的 PPTX
- `processed_images/` 裡的歸檔圖片
- Python 快取檔案
- 暫存壓縮圖片

以下資料夾會透過 `.gitkeep` 保留：

```text
images/
output_pptx/
processed_images/
```

---

## Quick Start

Windows：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

或直接指定壓縮大小、來源資料夾與輸出名稱：

```bash
python main.py --input images --name taipei_marathon --max-kb 300
```

---

## Git Workflow Example

如果要新增功能，建議開 feature branch：

```bash
git checkout main
git pull origin main
git checkout -b feature/new-feature
```

修改完成後：

```bash
git add .
git commit -m "Add new feature"
git push -u origin feature/new-feature
```

合併回 main：

```bash
git checkout main
git merge feature/new-feature
git push origin main
```

---

## License

This project is for personal and educational use.