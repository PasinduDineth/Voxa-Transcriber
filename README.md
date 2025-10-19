# 🎬 Video Transcriber - Desktop Application

A standalone Windows desktop application for transcribing video files to text using OpenAI's Whisper AI. Features a modern GUI built with Python Tkinter with **pre-bundled models** for offline use.

![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)

## ✨ Features

- **🖱️ User-Friendly GUI**: Simple drag-and-drop interface with file browser
- **🎤 AI-Powered Transcription**: Uses OpenAI Whisper for accurate speech-to-text
- **🌍 Multi-Language Support**: Automatically detects and transcribes 99+ languages
- **📊 Quality Options**: Choose from 3 bundled models (Good, Better, Best)
- **💾 Smart File Naming**: Files are named using the first words of the transcript
- **📦 Fully Bundled**: All models included - **NO downloads at runtime**
- **🔌 Offline Ready**: Works completely offline after building
- **🎯 Progress Tracking**: Real-time progress bar and status updates
- **🎵 Audio Extraction**: Automatically extracts and saves audio from videos

## 📦 Bundled Whisper Models

This application comes with **3 pre-bundled multilingual models**:

| Model | Size | Speed | Accuracy | Languages |
|-------|------|-------|----------|-----------|
| **Base** | 142 MB | ⚡⚡⚡⚡ | ⭐⭐⭐ | 99+ |
| **Small** | 466 MB | ⚡⚡⚡ | ⭐⭐⭐⭐ | 99+ |
| **Large-v3** | 2.9 GB | ⚡ | ⭐⭐⭐⭐⭐ | 99+ |

**Total bundled size: ~3.5 GB** - All models work offline!

## 🎥 Supported Video Formats

- MP4 (.mp4)
- AVI (.avi)
- MOV (.mov)
- MKV (.mkv)
- WMV (.wmv)
- FLV (.flv)
- WEBM (.webm)

## 📋 Prerequisites

Before building or running the app, ensure you have:

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Make sure to check "Add Python to PATH" during installation

2. **FFmpeg**
   - Download from: https://ffmpeg.org/download.html
   - Add FFmpeg to your system PATH
   - Verify installation: `ffmpeg -version`

## 🚀 Quick Start

### Option 1: Run in Development Mode (Recommended for testing)

```powershell
# Navigate to standalone folder
cd standalone

# Run the development script
.\run_dev.ps1
```

This will:
- Create a virtual environment
- Install all dependencies
- Launch the application

### Option 2: Build Standalone Executable with Bundled Models

```powershell
# Navigate to standalone folder
cd standalone

# Run the build script (downloads models + builds .exe)
.\build.ps1
```

The build process will:
1. Install all Python dependencies
2. **Download Whisper models** (base, small, large-v3) - ~3.5GB, one-time download
3. Bundle everything into a standalone `.exe`
4. Create the package at: `dist\VideoTranscriber\VideoTranscriber.exe`

**Build time**: 20-40 minutes (depending on internet speed for model download)

**Note**: Models are downloaded only once during the build process and are bundled into the executable.

### Option 3: Manual Model Download (if needed)

If you want to pre-download models separately:

```powershell
# Download all models (base, small, large-v3)
python download_models.py

# Then build
.\build.ps1
```

## 📖 How to Use

1. **Launch the Application**
   - Run `VideoTranscriber.exe` or use the dev script

2. **Select a Video File**
   - Click the "Browse..." button
   - Choose your video file

3. **Choose Model Quality**
   - **Base**: Good quality, 142MB (fast, good for most uses)
   - **Small**: Better quality, 466MB (balanced quality/speed)
   - **Large-v3**: Best quality, 2.9GB (professional quality, slower)
   - **All models are already bundled - no download needed!**

4. **Start Transcription**
   - Click "🎤 Start Transcription"
   - Wait for the process to complete (may take a few minutes)

5. **Check Results**
   - Transcript will appear in the output window
   - Files are saved in the same folder as the video:
     - `[first_words]_transcript.txt` - The full transcript
     - `[first_words]_audio.wav` - Extracted audio file

## 📁 Project Structure

```
standalone/
├── video_transcriber_app.py    # Main GUI application
├── transcription_engine.py     # Core transcription logic
├── download_models.py          # Pre-download Whisper models
├── create_icon.py              # Optional: Create app icon
├── requirements.txt            # Python dependencies
├── video_transcriber.spec      # PyInstaller configuration
├── build.ps1                   # Build script for executable
├── run_dev.ps1                 # Development run script
└── README.md                   # This file
```

### Optional: Custom Icon

To add a custom icon to the executable:

```powershell
# Install Pillow (if not already installed)
pip install Pillow

# Create the icon
python create_icon.py

# Then build
.\build.ps1
```

The icon will be automatically included if `icon.ico` exists in the standalone folder.

## 🔧 Manual Installation

If you prefer to install dependencies manually:

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run the app
python video_transcriber_app.py
```

## 🧠 Whisper Models Explained

The application comes with 3 bundled multilingual models:

| Model | Size | Speed | Accuracy | Best For |
|-------|------|-------|----------|----------|
| Base | 142 MB | ⚡⚡⚡⚡ | ⭐⭐⭐ | General use, fast results |
| Small | 466 MB | ⚡⚡⚡ | ⭐⭐⭐⭐ | Good balance quality/speed |
| Large-v3 | 2.9 GB | ⚡ | ⭐⭐⭐⭐⭐ | Professional, best accuracy |

**All models are pre-bundled and work offline!**

## 🌍 Supported Languages

The app automatically detects and transcribes 99+ languages including:

- English, Spanish, French, German, Italian
- Chinese, Japanese, Korean
- Arabic, Hindi, Portuguese, Russian
- Dutch, Polish, Turkish, Swedish
- And many more!

## ⚙️ Technical Details

### Dependencies
- **openai-whisper**: AI transcription engine
- **ffmpeg-python**: Audio/video processing
- **torch**: Neural network framework
- **tkinter**: GUI framework (included with Python)
- **pyinstaller**: Executable builder

### Bundled Models
The application bundles 3 Whisper models totaling ~3.5GB:
- `base.pt` (142 MB)
- `small.pt` (466 MB)
- `large-v3.pt` (2.9 GB)

These models are:
- Downloaded once during the build process
- Bundled into the executable
- Available offline (no internet needed at runtime)
- Support 99+ languages with auto-detection

### File Naming Logic
Files are automatically named using the first 8 words from the transcript:
- Invalid filename characters are removed
- Spaces are preserved (limited to 50 characters)
- Duplicate names get numbered suffixes (`_1`, `_2`, etc.)

Example:
- Transcript: "Today we're going to learn about machine learning..."
- Files: 
  - `Today we're going to learn about_transcript.txt`
  - `Today we're going to learn about_audio.wav`

## 🐛 Troubleshooting

### "FFmpeg not found" error
- Ensure FFmpeg is installed and in your system PATH
- Restart your terminal/PowerShell after installation
- Test with: `ffmpeg -version`

### Models not bundling during build
- Run `python download_models.py` manually first
- Check `%USERPROFILE%\.cache\whisper` for model files
- Ensure you have ~3.5GB free disk space
- Re-run `.\build.ps1`

### Build process fails
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check you have enough disk space (~10GB recommended)
- Try running as administrator

### "Python not recognized" error
- Reinstall Python and check "Add Python to PATH"
- Restart your terminal/PowerShell
- Test with: `python --version`

### Slow transcription
- Use Base model for faster processing
- Large-v3 model is slower but most accurate
- Longer videos naturally take more time

### Large executable size
- This is normal! The bundled models take ~3.5GB
- Distribution folder will be 4-5GB total
- Consider compressing the folder when distributing

### GUI not appearing
- Make sure you're not running in console mode
- Check if another instance is already running
- Try running `run_dev.ps1` for debugging

## 📝 Notes

- **Bundled Models**: Base, Small, and Large-v3 models are included (~3.5GB total)
- **No Internet Required**: Works completely offline after building
- **Model Storage**: Models are embedded in the executable during build
- **Memory Usage**: Large-v3 model requires up to 4.7GB RAM
- **Processing Time**: Depends on video length and model size (typically 2-10 minutes)
- **Distribution**: Share the entire `dist\VideoTranscriber` folder (4-5GB)
- **Standalone**: This project is independent from the `creator` and `backend` folders

## 🔒 Privacy

- All processing happens locally on your machine
- No data is sent to external servers
- No internet connection required for transcription
- Transcripts are saved only to your local disk

## 📄 License

This project uses OpenAI Whisper which is MIT licensed.

## 🤝 Contributing

This is a standalone application within the tiktok-faceless project. Feel free to modify and enhance!

## 💡 Tips

1. **For best quality**: Use "Large-v3" model (slower but most accurate)
2. **For speed**: Use "Base" model (fast and good quality)
3. **For balance**: Use "Small" model (good middle ground)
4. **For multiple files**: Process them one at a time for better stability
5. **Distribution**: Compress the `dist\VideoTranscriber` folder to reduce size
6. **Offline use**: No internet required after building - all models are bundled!

## 🆘 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify FFmpeg and Python installations
3. Try running in development mode for detailed error messages
4. Check the output window in the app for error details

---

**Powered by OpenAI Whisper** | Built with Python & Tkinter
