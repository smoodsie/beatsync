# Windows Quick Start Guide

Get the Beatport Downloader running on Windows in 5 minutes!

## Quick Install

### 1. Install Python (if not already installed)
Download from: https://www.python.org/downloads/
**Important**: Check "Add Python to PATH" during installation!

### 2. Install Dependencies
Open Command Prompt or PowerShell:
```cmd
pip install -r requirements.txt
```

### 3. Install FFmpeg
**Option A** - Using Chocolatey (easiest):
```cmd
choco install ffmpeg
```

**Option B** - Manual:
1. Download from https://ffmpeg.org/download.html
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to PATH

### 4. Verify Installation
```cmd
python check_dependencies.py
```

## Quick Usage

### Check Platform Setup
```cmd
python beatport_downloader.py --platform-info
```

### Download Tracks
```cmd
python beatport_downloader.py --json-file basshouse_t100.json
```

Files will download to: `C:\Users\YourName\Downloads\basshouse_t100\`

### Custom Download Location
```cmd
python beatport_downloader.py --json-file tracks.json --output-dir "D:\Music"
```

## Common Issues & Quick Fixes

### "yt-dlp not found"
```cmd
python -m pip install --upgrade yt-dlp
```

### "No tracks found"
```cmd
python -m yt_dlp --version
```
If this works, the downloader will automatically use it.

### Paths with spaces
Always use quotes:
```cmd
python beatport_downloader.py --json-file "C:\My Music\tracks.json"
```

## Need More Help?

See the full [Windows Guide](WINDOWS_GUIDE.md) for detailed troubleshooting.
