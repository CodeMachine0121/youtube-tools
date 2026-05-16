# yt-player

從 YouTube 下載影片或音訊，支援多種輸出格式。

## 依賴套件

### Python 套件

```bash
pip install -r requirements.txt
```

或使用 uv：

```bash
uv sync
```

### FFmpeg（必須）

音訊格式（`mp3` / `wav` / `aac` / `m4a`）轉檔需要 FFmpeg。

**Windows**

```powershell
# 選項 A — winget
winget install Gyan.FFmpeg

# 選項 B — Chocolatey
choco install ffmpeg
```

或從 [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) 手動下載，將 `bin/` 目錄加入系統 PATH。

**macOS**

```bash
brew install ffmpeg
```

**Linux**

```bash
sudo apt install ffmpeg       # Debian / Ubuntu
sudo dnf install ffmpeg       # Fedora
```

確認安裝成功：

```bash
ffmpeg -version
```

## 使用方式

```bash
python main.py -u <youtube-url> -t <format>
```

| 參數 | 說明 |
|------|------|
| `-u` | YouTube 影片網址 |
| `-t` | 輸出格式（見下表） |

### 支援格式

| 格式 | 類型 | 需要 FFmpeg |
|------|------|:-----------:|
| `mp3` | 音訊 | ✓ |
| `wav` | 音訊 | ✓ |
| `aac` | 音訊 | ✓ |
| `m4a` | 音訊 | ✓ |
| `mp4` | 影片 | - |
| `webm` | 影片 | - |

### 範例

```bash
# 下載為 mp3
python main.py -u https://www.youtube.com/watch?v=xxxxx -t mp3

# 下載為 mp4
python main.py -u https://www.youtube.com/watch?v=xxxxx -t mp4
```

檔案會儲存在當前目錄，檔名為影片標題。
