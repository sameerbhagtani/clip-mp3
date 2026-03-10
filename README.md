# 🎵 ClipMP3

A universal, high-precision CLI utility to download and clip specific sections of YouTube videos directly into high-quality MP3s.

No bloated GUI, no subscription services - just a simple Python script and a text file.

## 🚀 Features

- **Universal Compatibility:** Works on Windows, macOS, and Linux.
- **Timestamp Precision:** Uses keyframe-aware cutting to ensure clips start exactly when you want.
- **Smart Skip:** Detects existing files in your library to avoid redundant downloads.
- **Robust Cleanup:** Automatically scrubs broken `.webm` or `.part` files if a download is interrupted.
- **High Fidelity:** Extracts audio at the highest available bitrate (VBR 0 / ~320kbps).

## 🛠️ Prerequisites

ClipMP3 requires two industry-standard media tools to be installed on your system:

1. [yt-dlp](https://github.com/yt-dlp/yt-dlp): The powerhouse media downloader.
2. [FFmpeg](https://ffmpeg.org): The engine that handles audio conversion and clipping.

_Ensure both are added to your system's PATH._

## 📖 How to Use

### 1. The `songs.txt` Format

The script reads from a file named `songs.txt` in the same directory. Each line defines one audio clip using a pipe-delimited (`|`) format:

**`URL | START_TIME | END_TIME | FILENAME`**

| Field          | Description                                              |
| :------------- | :------------------------------------------------------- |
| **URL**        | The full YouTube link.                                   |
| **START_TIME** | Start time in seconds. Use `-` or `0` for the beginning. |
| **END_TIME**   | End time in seconds. Use `-` for the end of the video.   |
| **FILENAME**   | The desired name (the script adds `.mp3` automatically). |

_An example `songs.txt` file is included in this repository to help you get started._

### 2. Execution

Run the script from your terminal:

**On Linux/macOS:**

```bash
python3 main.py
```

**On Windows:**

```powershell
python main.py
```
