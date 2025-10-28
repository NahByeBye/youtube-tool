# YouTube Downloader

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Made with Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red.svg)](https://github.com/NahByeBye)

Professional command-line application for downloading videos and extracting audio from YouTube with full quality and format selection support.

Developed by [NahByeBye](https://github.com/NahByeBye)

## Architecture

### Project Structure

```
yt-tool/
├── youtube_downloader.py    Main script with object-oriented architecture
├── start.bat                Launcher and automatic configuration script
├── requirements.txt         Python dependencies
├── README.md               Documentation
├── .gitignore              Git configuration
├── venv/                   Python virtual environment (generated)
└── Downloads/              Download directory (generated)
```

### Software Architecture

The program is structured in several specialized classes:

- **Application**: Main entry point and workflow orchestration
- **UIManager**: User interface and display management
- **DownloadManager**: Download management via yt-dlp
- **URLValidator**: YouTube URL validation and normalization
- **Translator**: Multi-language support (English/French)
- **Enums**: VideoQuality, AudioQuality, VideoFormat, AudioFormat, MediaType
- **DownloadConfig**: Download configuration (dataclass)

## Features

## Features

### Multi-Language Support

- **English** and **French** interface
- Language selection on first launch
- Preference saved for future use

### Video Download

Supported qualities:
- 480p (SD)
- 720p (HD)
- 1080p (Full HD)
- 1440p (2K)
- 2160p (4K)
- Best quality available

Output formats:
- MP4 (recommended for universal compatibility)
- MKV (flexible container)
- WEBM (web optimized)
- AVI (legacy compatibility)

### Audio Extraction

Supported qualities:
- 128 kbps (low quality)
- 192 kbps (standard quality)
- 256 kbps (high quality)
- 320 kbps (very high quality)

Output formats:
- MP3 (universal compatibility)
- M4A (AAC - optimal quality/size ratio)
- OPUS (modern high-efficiency codec)
- FLAC (lossless)
- WAV (uncompressed)

### Additional Features

- Display video metadata (title, author, duration, views, etc.)
- Robust YouTube URL validation
- Complete error handling
- Colored interface with clear states
- Direct access to download folder
- Customizable download location (Downloads, Desktop, Custom folder)

## Installation

### Prerequisites

- Windows 10/11
- Python 3.7 or higher
- Internet connection

### Python Installation

1. Download Python from https://www.python.org/downloads/
2. During installation, check **"Add Python to PATH"**
3. Restart computer after installation

### Launch

Run `start.bat` by double-clicking it.

The script automatically performs:
1. Python installation verification
2. Isolated virtual environment creation
3. Dependencies installation (yt-dlp, colorama)
4. Application launch

## Usage

### Language Selection

On first launch, select your preferred language:
- English
- French

Your choice will be saved for future sessions.

### Main Menu

```
[1] Download a video
[2] Download audio only
[3] Show detailed video information
[4] Configure destination folder
[5] Open downloads folder
[6] Quit
```

### Video Download Workflow

1. Select option 1
2. Enter complete YouTube URL
3. Choose desired video quality
4. Select output format
5. Download starts automatically

### Audio Extraction Workflow

1. Select option 2
2. Enter complete YouTube URL
3. Choose audio quality (bitrate)
4. Select audio format
5. Extraction starts automatically

### Metadata Viewing

1. Select option 3
2. Enter YouTube URL
3. Display information: title, author, duration, views, formats available

### Destination Configuration

1. Select option 4
2. Choose from:
   - System Downloads folder
   - Desktop
   - Program folder
   - Custom folder (specify path)
3. Configuration is saved automatically

## Supported URLs

Recognized YouTube formats:
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://www.youtube.com/v/VIDEO_ID`

## Dependencies

### Python

- **yt-dlp** (>= 2023.10.13): YouTube download engine
- **colorama** (>= 0.4.6): Windows terminal color support

## Technical Configuration

### yt-dlp

The program uses the following options:

**For videos:**
```
-f [format_selection]
--merge-output-format [format]
-o [output_template]
```

**For audio:**
```
-x (audio extraction)
--audio-format [format]
--audio-quality [bitrate]
-o [output_template]
```

### Error Handling

- URL validation before download
- yt-dlp installation verification
- Subprocess error management
- Detailed error messages with solutions

## Recommendations

### Quality Choice

**For general use:**
- Video: 1080p MP4
- Audio: 192 kbps MP3

**For archiving:**
- Video: Best quality MKV
- Audio: FLAC

**For mobile/streaming:**
- Video: 720p MP4
- Audio: 192 kbps M4A

**For limited space:**
- Video: 480p WEBM
- Audio: 128 kbps OPUS

## Troubleshooting

### Python not recognized

**Symptom:** Message "Python is not installed"

**Solutions:**
1. Reinstall Python with "Add to PATH" option
2. Restart computer
3. Manually verify: open cmd.exe and type `python --version`

### Virtual environment creation failure

**Solutions:**
1. Run start.bat as administrator
2. Check folder permissions
3. Temporarily disable antivirus

### Dependencies installation failure

**Solutions:**
1. Check internet connection
2. Manually execute: `pip install yt-dlp colorama`
3. Use proxy if necessary

### Download failure

**Possible causes:**
- Invalid or incorrect URL
- Private or geographically restricted video
- Internet connection problem
- Deleted video

**Solutions:**
1. Verify URL in browser
2. Test with another video
3. Update yt-dlp: `pip install --upgrade yt-dlp`

## Legal Compliance

**WARNING:** This tool is intended exclusively for personal use in compliance with YouTube's terms of service and applicable copyright laws.

Authorized uses:
- Downloading your own videos
- Creative Commons licensed content
- Videos with explicit permission from rights holder

Prohibited uses:
- Copyrighted content without permission
- Distribution or commercialization of downloaded content
- Violation of YouTube's terms of service

## Technologies

- **Language:** Python 3.7+
- **CLI Framework:** Colorama for colored interface
- **Download Engine:** yt-dlp (youtube-dl fork)
- **Package Manager:** pip
- **Environment:** venv (Python virtual environment)

## Performance

### Download Speed

Speed depends on:
- Available internet bandwidth
- YouTube server load
- Selected quality and format

### Disk Space

Estimates per minute of video:

**Video:**
- 480p MP4: ~10-15 MB/min
- 720p MP4: ~20-30 MB/min
- 1080p MP4: ~40-60 MB/min
- 1440p MP4: ~80-120 MB/min
- 4K MP4: ~150-250 MB/min

**Audio:**
- 128 kbps: ~1 MB/min
- 192 kbps: ~1.4 MB/min
- 256 kbps: ~1.9 MB/min
- 320 kbps: ~2.4 MB/min
- FLAC: ~25-35 MB/min

## Support and Maintenance

For any questions or issues:
1. Consult the Troubleshooting section
2. Verify all prerequisites are installed
3. Ensure you're using the latest version of Python and yt-dlp

## Contribution

Les contributions sont les bienvenues ! Consultez [CONTRIBUTING.md](CONTRIBUTING.md) pour plus d'informations.

## Auteur

**NahByeBye**
- GitHub: [@NahByeBye](https://github.com/NahByeBye)

## Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour plus de détails.

### Dépendances open source

Ce projet utilise les logiciels open source suivants:
- yt-dlp: Unlicense
- colorama: BSD License

## Remerciements

Merci à tous les contributeurs du projet yt-dlp pour leur excellent travail.

---

⭐ Si vous aimez ce projet, n'hésitez pas à lui donner une étoile sur GitHub !
