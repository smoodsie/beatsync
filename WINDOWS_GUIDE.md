# Windows Compatibility Guide

This guide explains how to use the Beatport Downloader on Windows and troubleshoot common issues.

## Key Changes for Windows Compatibility

### 1. Platform-Aware yt-dlp Detection

The downloader now automatically detects and uses the correct yt-dlp command for your system:
- Tries `yt-dlp` directly (if in PATH)
- Tries `yt-dlp.exe` (Windows executable)
- Tries `python -m yt_dlp` (Python module invocation)
- Tries `python3 -m yt_dlp` (alternative Python command)

### 2. Windows-Friendly Default Directories

**Windows**: Downloads to `%USERPROFILE%\Downloads\{json_filename}\`
- Example: `C:\Users\YourName\Downloads\basshouse_t100\`

**macOS/Linux**: Downloads to `~/Music/{json_filename}/` or `~/Downloads/{json_filename}/`
- Example: `/Users/YourName/Music/basshouse_t100/`

### 3. Enhanced Filename Sanitization

Windows has additional filename restrictions that are now handled:
- Removes invalid characters: `< > : " / \ | ? *`
- Handles Windows reserved names: `CON`, `PRN`, `AUX`, `NUL`, `COM1-9`, `LPT1-9`
- Prevents filenames ending with dots or spaces
- Limits path length to avoid Windows MAX_PATH issues (260 characters)

### 4. Cross-Platform Path Resolution

All file paths now work correctly on Windows:
- Album art relative paths (e.g., `./folder/art.jpg`) are resolved correctly
- Uses Windows backslashes internally while maintaining compatibility with forward slashes
- Handles mixed path separators gracefully

## Installation on Windows

### Step 1: Install Python

1. Download Python from https://www.python.org/downloads/
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Verify installation:
   ```cmd
   python --version
   ```

### Step 2: Install Dependencies

Open Command Prompt or PowerShell and run:

```cmd
pip install -r requirements.txt
```

This installs:
- requests
- beautifulsoup4
- yt-dlp
- lxml
- selenium
- webdriver-manager
- mutagen

### Step 3: Install FFmpeg

#### Option A: Using Chocolatey (Recommended)
```cmd
choco install ffmpeg
```

#### Option B: Manual Installation
1. Download FFmpeg from https://ffmpeg.org/download.html
2. Extract to `C:\ffmpeg`
3. Add `C:\ffmpeg\bin` to your PATH environment variable:
   - Search for "Environment Variables" in Start menu
   - Click "Environment Variables..."
   - Under "System variables", find "Path" and click "Edit"
   - Click "New" and add `C:\ffmpeg\bin`
   - Click "OK" to save

### Step 4: Verify Installation

Run the dependency checker:

```cmd
python check_dependencies.py
```

You should see all green checkmarks (✓).

## Usage on Windows

### Check Platform Information

```cmd
python beatport_downloader.py --platform-info
```

This shows:
- Your operating system
- Python version
- Default download directory
- yt-dlp command being used

### Download Tracks from JSON File

```cmd
python beatport_downloader.py --json-file basshouse_t100.json
```

By default, tracks will be downloaded to:
```
%USERPROFILE%\Downloads\basshouse_t100\
```

### Specify Custom Output Directory

```cmd
python beatport_downloader.py --json-file basshouse_t100.json --output-dir "D:\Music\Beatport"
```

**Note**: Use quotes around paths with spaces!

### Choose Download Source

```cmd
# Auto mode (default) - searches both SoundCloud & YouTube
python beatport_downloader.py --json-file tracks.json --source auto

# SoundCloud only
python beatport_downloader.py --json-file tracks.json --source soundcloud

# YouTube only
python beatport_downloader.py --json-file tracks.json --source youtube
```

## Troubleshooting on Windows

### Issue 1: "yt-dlp not found"

**Symptoms**: Error message saying yt-dlp cannot be found

**Solutions**:

1. Check if yt-dlp Python module is installed:
   ```cmd
   python -m yt_dlp --version
   ```

2. Reinstall yt-dlp:
   ```cmd
   python -m pip install --upgrade yt-dlp
   ```

3. Add Python Scripts folder to PATH:
   - Find your Python installation (e.g., `C:\Users\YourName\AppData\Local\Programs\Python\Python311`)
   - Add the `Scripts` subfolder to PATH (e.g., `C:\Users\YourName\AppData\Local\Programs\Python\Python311\Scripts`)

4. Use the module invocation method:
   The downloader automatically tries `python -m yt_dlp` if `yt-dlp` command is not found.

### Issue 2: "No tracks found on SoundCloud or YouTube"

**Symptoms**: All tracks show "Not found on either SoundCloud or YouTube"

**Causes**:
- yt-dlp not functioning correctly
- Network connectivity issues
- Antivirus blocking subprocess calls

**Solutions**:

1. Test yt-dlp manually:
   ```cmd
   python -m yt_dlp "ytsearch:test"
   ```

2. Check your internet connection

3. Temporarily disable antivirus and try again

4. Update yt-dlp to the latest version:
   ```cmd
   python -m pip install --upgrade yt-dlp
   ```

5. Check Windows Firewall settings for Python

### Issue 3: "Permission denied" or "Access denied"

**Symptoms**: Cannot write files to the download directory

**Solutions**:

1. Run Command Prompt as Administrator

2. Choose a different download directory:
   ```cmd
   python beatport_downloader.py --json-file tracks.json --output-dir "C:\Users\YourName\Music"
   ```

3. Check folder permissions:
   - Right-click the folder → Properties → Security
   - Ensure your user account has "Write" permission

### Issue 4: Paths with Spaces Not Working

**Symptoms**: Error finding JSON file or output directory

**Solution**: Always use quotes around paths with spaces:

```cmd
# Correct
python beatport_downloader.py --json-file "C:\My Music\tracks.json"

# Incorrect
python beatport_downloader.py --json-file C:\My Music\tracks.json
```

### Issue 5: Album Art Not Loading

**Symptoms**: Metadata applied but no album art

**Causes**:
- Relative paths in JSON not resolving correctly
- Image file not found

**Solutions**:

1. Check that album art paths in JSON are correct:
   ```json
   {
     "album_art": "./images/cover.jpg"
   }
   ```

2. Ensure image files are in the correct location relative to the JSON file

3. Use absolute paths or URLs for album art:
   ```json
   {
     "album_art": "C:\\Users\\YourName\\Music\\images\\cover.jpg"
   }
   ```
   or
   ```json
   {
     "album_art": "https://example.com/cover.jpg"
   }
   ```

### Issue 6: Console Window Flashing

**Symptoms**: Brief console windows appear and disappear during downloads

**Explanation**: This is normal on Windows when running subprocess commands. The downloader now uses `CREATE_NO_WINDOW` flag to minimize this, but it may still occur briefly.

### Issue 7: Long File Paths

**Symptoms**: Error saying "The filename, directory name, or volume label syntax is incorrect"

**Cause**: Windows has a 260-character path limit by default

**Solutions**:

1. Use shorter output directory paths:
   ```cmd
   python beatport_downloader.py --json-file tracks.json --output-dir "C:\Music"
   ```

2. Enable long path support in Windows 10/11:
   - Run `regedit` as Administrator
   - Navigate to `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem`
   - Set `LongPathsEnabled` to `1`
   - Restart your computer

## Testing Your Setup

### 1. Run Dependency Check

```cmd
python check_dependencies.py
```

Expected output:
```
Platform: windows
Default download directory: C:\Users\YourName\Downloads

✓ requests is installed
✓ beautifulsoup4 is installed
✓ yt-dlp is available (command: python -m yt_dlp)
✓ lxml is installed
✓ mutagen is installed
✓ ffmpeg is installed
```

### 2. Run Platform Test

```cmd
python test_platform.py
```

This verifies:
- Platform detection
- Default directory resolution
- yt-dlp detection
- Filename sanitization
- Album art path resolution

### 3. Test Download (Single Track)

Create a test JSON file `test_track.json`:

```json
[
  {
    "artist": "Deadmau5",
    "track": "Strobe",
    "url": "https://www.beatport.com/track/strobe/123456",
    "genre": "Progressive House",
    "bpm_key": "128 BPM, D minor"
  }
]
```

Run:
```cmd
python beatport_downloader.py --json-file test_track.json
```

## Advanced Configuration

### Environment Variables

You can set these environment variables to customize behavior:

```cmd
# Set custom download directory
set BEATPORT_DOWNLOAD_DIR=D:\Music\Beatport

# Run with custom directory
python beatport_downloader.py --json-file tracks.json --output-dir %BEATPORT_DOWNLOAD_DIR%
```

### Batch Processing

Create a batch file `download.bat`:

```batch
@echo off
echo Starting Beatport Downloads...
python beatport_downloader.py --json-file basshouse_t100.json
python beatport_downloader.py --json-file techhouse_t100.json
python beatport_downloader.py --json-file melodictech_t100.json
echo All downloads completed!
pause
```

Run the batch file by double-clicking it.

## Getting Help

If you encounter issues not covered in this guide:

1. Check the main README.md for general usage information
2. Run the platform diagnostics:
   ```cmd
   python beatport_downloader.py --platform-info
   ```
3. Check the console output for specific error messages
4. Ensure all dependencies are up to date:
   ```cmd
   python -m pip install --upgrade -r requirements.txt
   ```

## Performance Notes for Windows

- First-time downloads may be slower due to Windows Defender scanning
- SSD drives are recommended for better performance
- Close unnecessary applications to free up system resources
- Consider adding Python and download directory to Windows Defender exclusions (only if you trust the source)
