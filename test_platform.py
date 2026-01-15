#!/usr/bin/env python3
"""
Test script to verify platform detection and path handling.
"""

from platform_utils import PlatformUtils
from pathlib import Path


def test_platform_detection():
    """Test platform detection."""
    print("=" * 60)
    print("Platform Detection Test")
    print("=" * 60)

    platform = PlatformUtils.get_platform()
    print(f"Detected platform: {platform}")
    print(f"Expected: windows, macos, or linux")
    print()


def test_default_directory():
    """Test default directory detection."""
    print("=" * 60)
    print("Default Directory Test")
    print("=" * 60)

    default_dir = PlatformUtils.get_default_music_dir()
    print(f"Default directory: {default_dir}")
    print(f"Directory exists: {default_dir.exists()}")
    print()


def test_ytdlp_detection():
    """Test yt-dlp command detection."""
    print("=" * 60)
    print("yt-dlp Detection Test")
    print("=" * 60)

    ytdlp_cmd = PlatformUtils.find_ytdlp_command()
    if ytdlp_cmd:
        print(f"✓ yt-dlp found: {' '.join(ytdlp_cmd)}")
    else:
        print("✗ yt-dlp NOT found")
    print()


def test_filename_sanitization():
    """Test filename sanitization."""
    print("=" * 60)
    print("Filename Sanitization Test")
    print("=" * 60)

    test_cases = [
        'Artist - Track Name.mp3',
        'Artist/Track:Name*.mp3',
        'CON.mp3',
        'Track<>Name?.mp3',
        'A' * 300 + '.mp3',
    ]

    for filename in test_cases:
        sanitized = PlatformUtils.sanitize_filename(filename)
        print(f"Original:  {filename[:50]}{'...' if len(filename) > 50 else ''}")
        print(f"Sanitized: {sanitized}")
        print()


def test_album_art_resolution():
    """Test album art path resolution."""
    print("=" * 60)
    print("Album Art Path Resolution Test")
    print("=" * 60)

    json_dir = "/test/directory"

    test_cases = [
        ('http://example.com/art.jpg', 'http://example.com/art.jpg'),
        ('https://example.com/art.jpg', 'https://example.com/art.jpg'),
        ('./folder/art.jpg', None),
        ('../art.jpg', None),
        ('art.jpg', None),
        ('/absolute/path/art.jpg', '/absolute/path/art.jpg'),
    ]

    for input_path, expected_prefix in test_cases:
        resolved = PlatformUtils.resolve_album_art_path(input_path, json_dir)
        print(f"Input:    {input_path}")
        print(f"Resolved: {resolved}")
        if expected_prefix:
            print(f"Expected: {expected_prefix}")
        print()


def test_subprocess_kwargs():
    """Test subprocess keyword arguments."""
    print("=" * 60)
    print("Subprocess Kwargs Test")
    print("=" * 60)

    kwargs = PlatformUtils.get_subprocess_kwargs()
    print(f"Subprocess kwargs: {kwargs}")
    print()


def main():
    """Run all tests."""
    PlatformUtils.print_platform_info()
    print()

    test_platform_detection()
    test_default_directory()
    test_ytdlp_detection()
    test_filename_sanitization()
    test_album_art_resolution()
    test_subprocess_kwargs()

    print("=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == '__main__':
    main()
