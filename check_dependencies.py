#!/usr/bin/env python3
"""
Check if all required dependencies are installed.
Run this before using the Beatport downloader.
"""

import sys
import subprocess
from platform_utils import PlatformUtils


def check_python_module(module_name, package_name=None):
    """Check if a Python module is installed."""
    if package_name is None:
        package_name = module_name

    try:
        __import__(module_name)
        print(f"✓ {package_name} is installed")
        return True
    except ImportError:
        print(f"✗ {package_name} is NOT installed")
        return False


def check_command(command_name):
    """Check if a command-line tool is installed."""
    try:
        kwargs = PlatformUtils.get_subprocess_kwargs()
        kwargs['timeout'] = 5
        result = subprocess.run(
            [command_name, '--version'],
            **kwargs
        )
        if result.returncode == 0:
            print(f"✓ {command_name} is installed")
            return True
        else:
            print(f"✗ {command_name} is NOT installed")
            return False
    except FileNotFoundError:
        print(f"✗ {command_name} is NOT installed")
        return False
    except Exception:
        print(f"? {command_name} check failed")
        return False


def check_ytdlp_advanced():
    """Check for yt-dlp with advanced detection methods."""
    ytdlp_cmd = PlatformUtils.find_ytdlp_command()
    if ytdlp_cmd:
        print(f"✓ yt-dlp is available (command: {' '.join(ytdlp_cmd)})")
        return True
    else:
        print(f"✗ yt-dlp is NOT available")
        return False


def main():
    """Check all dependencies."""
    print("=" * 60)
    print("Checking Beatport Downloader Dependencies")
    print("=" * 60)
    print()

    current_platform = PlatformUtils.get_platform()
    print(f"Platform: {current_platform}")
    print(f"Default download directory: {PlatformUtils.get_default_music_dir()}")
    print()

    all_ok = True

    print("Python Modules:")
    print("-" * 60)
    all_ok &= check_python_module('requests')
    all_ok &= check_python_module('bs4', 'beautifulsoup4')
    all_ok &= check_python_module('yt_dlp', 'yt-dlp')
    all_ok &= check_python_module('lxml')
    all_ok &= check_python_module('mutagen')

    print()
    print("Command-line Tools:")
    print("-" * 60)
    all_ok &= check_ytdlp_advanced()
    all_ok &= check_command('ffmpeg')

    print()
    print("=" * 60)
    if all_ok:
        print("✓ All dependencies are installed!")
        print()
        print("You're ready to use the Beatport downloader.")
        print("Run: python beatport_downloader.py --platform-info")
        print("     to see detailed platform information")
        print()
        print("Run: python beatport_downloader.py --json-file <file.json>")
        print("     to start downloading tracks")
    else:
        print("✗ Some dependencies are missing.")
        print()
        print("To install Python dependencies, run:")
        print("  pip install -r requirements.txt")
        print()
        print("To install ffmpeg:")
        print("  macOS:    brew install ffmpeg")
        print("  Ubuntu:   sudo apt install ffmpeg")
        print("  Windows:  Download from https://ffmpeg.org/download.html")
        print()
        if current_platform == 'windows':
            print("Windows-specific notes:")
            print("  - If yt-dlp is not found, ensure Python Scripts folder is in PATH")
            print("  - Try: python -m pip install --upgrade yt-dlp")
            print("  - Or add C:\\Users\\YourUsername\\AppData\\Local\\Programs\\Python\\PythonXX\\Scripts to PATH")
    print("=" * 60)

    sys.exit(0 if all_ok else 1)


if __name__ == '__main__':
    main()
