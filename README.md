# 🎵 YT MP3 Tray Downloader

A lightweight Windows system tray application that downloads YouTube audio and converts it into high-quality MP3 files using `yt-dlp` and `FFmpeg`.

The app runs silently in the background and provides an easy right-click tray menu for downloading audio.

---

## ✨ Features

- 🎵 System tray application
- 🖱 Right-click tray menu
- 🔗 YouTube URL downloader
- 📋 Clipboard support
  - Ctrl + V paste
  - Paste button
  - Automatic YouTube link detection
- 📄 Copy URL button
- 🗑 Clear input button
- ⬇ Background downloads
- 🎧 MP3 conversion
- 🔊 320kbps audio quality
- 🖼 Thumbnail embedding
- 📝 Metadata embedding
- 📂 Opens Downloads folder
- 📜 Download history tracking
- 🔔 Tray notifications
- ⚙ Automatic dependency checking

---

# 📋 Requirements

## Operating System

- Windows 10/11 recommended

## Python

Python 3.10+ recommended.

Download:

https://www.python.org/downloads/

Make sure Python is added to PATH during installation.

---

# 📦 Installation

Clone or download the project.

Install required Python packages:

```bash
pip install pystray pillow yt-dlp
