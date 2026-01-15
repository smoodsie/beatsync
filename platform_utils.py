"""
Platform-specific utilities for cross-platform compatibility.
Handles platform detection, path configuration, and command resolution.
"""

import os
import sys
import platform
import subprocess
from pathlib import Path
from typing import List, Optional


class PlatformUtils:
    """Utilities for cross-platform compatibility."""

    @staticmethod
    def get_platform() -> str:
        """
        Get the current platform.

        Returns:
            'windows', 'macos', or 'linux'
        """
        system = platform.system().lower()
        if system == 'windows':
            return 'windows'
        elif system == 'darwin':
            return 'macos'
        else:
            return 'linux'

    @staticmethod
    def get_default_music_dir() -> Path:
        """
        Get the default music/downloads directory for the current platform.

        Returns:
            Path object for the default directory
        """
        home = Path.home()
        current_platform = PlatformUtils.get_platform()

        if current_platform == 'windows':
            downloads_dir = home / 'Downloads'
            if downloads_dir.exists():
                return downloads_dir
            return home / 'Music'
        else:
            music_dir = home / 'Music'
            if music_dir.exists():
                return music_dir
            return home / 'Downloads'

    @staticmethod
    def find_ytdlp_command() -> Optional[List[str]]:
        """
        Find the working yt-dlp command for the current platform.

        Returns:
            List of command parts (e.g., ['yt-dlp'] or ['python', '-m', 'yt_dlp'])
            or None if yt-dlp cannot be found
        """
        commands_to_try = [
            ['yt-dlp'],
            ['yt-dlp.exe'],
            [sys.executable, '-m', 'yt_dlp'],
            ['python', '-m', 'yt_dlp'],
            ['python3', '-m', 'yt_dlp'],
        ]

        for cmd in commands_to_try:
            try:
                result = subprocess.run(
                    cmd + ['--version'],
                    capture_output=True,
                    text=True,
                    timeout=5,
                    creationflags=subprocess.CREATE_NO_WINDOW if PlatformUtils.get_platform() == 'windows' and hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
                )
                if result.returncode == 0:
                    return cmd
            except (FileNotFoundError, subprocess.TimeoutExpired, Exception):
                continue

        return None

    @staticmethod
    def sanitize_filename(filename: str, max_length: int = 200) -> str:
        """
        Sanitize filename for the current platform.
        More aggressive on Windows due to additional restrictions.

        Args:
            filename: Original filename
            max_length: Maximum filename length (default 200 to leave room for path)

        Returns:
            Sanitized filename
        """
        current_platform = PlatformUtils.get_platform()

        if current_platform == 'windows':
            invalid_chars = '<>:"/\\|?*'

            for char in invalid_chars:
                filename = filename.replace(char, '_')

            reserved_names = [
                'CON', 'PRN', 'AUX', 'NUL',
                'COM1', 'COM2', 'COM3', 'COM4', 'COM5', 'COM6', 'COM7', 'COM8', 'COM9',
                'LPT1', 'LPT2', 'LPT3', 'LPT4', 'LPT5', 'LPT6', 'LPT7', 'LPT8', 'LPT9'
            ]

            name_without_ext = filename.rsplit('.', 1)[0] if '.' in filename else filename
            if name_without_ext.upper() in reserved_names:
                filename = '_' + filename

            filename = filename.rstrip('. ')
        else:
            invalid_chars = '<>:"/\\|?*'
            for char in invalid_chars:
                filename = filename.replace(char, '_')

        filename = filename.strip()

        if len(filename) > max_length:
            name_part, ext = os.path.splitext(filename)
            filename = name_part[:max_length - len(ext)] + ext

        return filename

    @staticmethod
    def resolve_album_art_path(album_art_path: str, json_file_dir: str) -> str:
        """
        Resolve album art path to absolute path, handling relative paths correctly.

        Args:
            album_art_path: Album art path (can be relative or absolute)
            json_file_dir: Directory where the JSON file is located

        Returns:
            Resolved absolute path
        """
        if album_art_path.startswith(('http://', 'https://')):
            return album_art_path

        art_path = Path(album_art_path)

        if art_path.is_absolute():
            return str(art_path)

        json_dir = Path(json_file_dir)
        resolved = json_dir / art_path

        return str(resolved.resolve())

    @staticmethod
    def get_subprocess_kwargs() -> dict:
        """
        Get platform-specific subprocess keyword arguments.

        Returns:
            Dictionary of kwargs to pass to subprocess.run()
        """
        kwargs = {
            'capture_output': True,
            'text': True,
        }

        if PlatformUtils.get_platform() == 'windows' and hasattr(subprocess, 'CREATE_NO_WINDOW'):
            kwargs['creationflags'] = subprocess.CREATE_NO_WINDOW

        return kwargs

    @staticmethod
    def print_platform_info():
        """Print platform detection information for diagnostics."""
        current_platform = PlatformUtils.get_platform()
        default_dir = PlatformUtils.get_default_music_dir()
        ytdlp_cmd = PlatformUtils.find_ytdlp_command()

        print("=" * 60)
        print("Platform Information")
        print("=" * 60)
        print(f"Operating System: {platform.system()} ({current_platform})")
        print(f"Python Version: {sys.version.split()[0]}")
        print(f"Default Music/Downloads Directory: {default_dir}")
        print(f"yt-dlp Command: {' '.join(ytdlp_cmd) if ytdlp_cmd else 'NOT FOUND'}")
        print("=" * 60)
