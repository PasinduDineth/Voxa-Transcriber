# Build Script for Video Transcriber Desktop App
# This script builds a standalone Windows executable with bundled Whisper models

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Video Transcriber - Build Script" -ForegroundColor Cyan
Write-Host "With Bundled Whisper Models" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Python not found! Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

# Check if FFmpeg is installed
Write-Host "Checking FFmpeg installation..." -ForegroundColor Yellow
try {
    $ffmpegVersion = ffmpeg -version 2>&1 | Select-Object -First 1
    Write-Host "Found: $($ffmpegVersion.Split(' ')[0..2] -join ' ')" -ForegroundColor Green
} catch {
    Write-Host "FFmpeg not found!" -ForegroundColor Red
    Write-Host "Please install FFmpeg and add it to PATH:" -ForegroundColor Yellow
    Write-Host "Download from: https://ffmpeg.org/download.html" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Step 1: Installing dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install dependencies!" -ForegroundColor Red
    exit 1
}
Write-Host "Dependencies installed successfully" -ForegroundColor Green

Write-Host ""
Write-Host "Step 2: Downloading Whisper models..." -ForegroundColor Yellow
Write-Host "This will download: base (142MB), small (466MB), large-v3 (2.9GB)" -ForegroundColor Cyan
Write-Host "Total: ~3.5GB - This may take 10-30 minutes..." -ForegroundColor Cyan
Write-Host ""

# Check if models already exist
$modelsDir = "$env:USERPROFILE\.cache\whisper"
$allModelsExist = $true
$modelFiles = @("base.pt", "small.pt", "large-v3.pt")

foreach ($modelFile in $modelFiles) {
    $modelPath = Join-Path $modelsDir $modelFile
    if (-not (Test-Path $modelPath)) {
        $allModelsExist = $false
        break
    }
}

if ($allModelsExist) {
    Write-Host "All models already downloaded!" -ForegroundColor Green
    Write-Host "Skipping download step..." -ForegroundColor Yellow
} else {
    Write-Host "Downloading models..." -ForegroundColor Yellow
    python download_models.py
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to download models!" -ForegroundColor Red
        Write-Host "You can manually download them later and rebuild." -ForegroundColor Yellow
        $response = Read-Host "Continue building without bundled models? (y/n)"
        if ($response -ne "y") {
            exit 1
        }
    } else {
        Write-Host "Models downloaded successfully" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Step 3: Building executable with PyInstaller..." -ForegroundColor Yellow
Write-Host "This will bundle the models into the executable..." -ForegroundColor Cyan
pyinstaller video_transcriber.spec --clean

if ($LASTEXITCODE -ne 0) {
    Write-Host "Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Build completed successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The executable is located at:" -ForegroundColor Yellow
Write-Host "  dist\VideoTranscriber\VideoTranscriber.exe" -ForegroundColor White
Write-Host ""

# Check bundled size
$distFolder = "dist\VideoTranscriber"
if (Test-Path $distFolder) {
    $folderSize = (Get-ChildItem $distFolder -Recurse | Measure-Object -Property Length -Sum).Sum / 1GB
    Write-Host "Package size: $([math]::Round($folderSize, 2)) GB" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "IMPORTANT:" -ForegroundColor Yellow
Write-Host "- All Whisper models are bundled in the executable" -ForegroundColor White
Write-Host "- No internet connection needed for transcription" -ForegroundColor White
Write-Host "- Users can select model quality in the app" -ForegroundColor White
Write-Host "- Distribute the entire 'dist\VideoTranscriber' folder" -ForegroundColor White
Write-Host ""
