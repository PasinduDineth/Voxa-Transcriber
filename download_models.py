"""
Pre-download Whisper Models Script
Downloads the best multilingual Whisper models for bundling with the app
"""

import whisper
import os
import sys
from pathlib import Path

# Best multilingual models to bundle
MODELS_TO_DOWNLOAD = [
    "base",      # 142MB - Good quality, fast
    "small",     # 466MB - Better quality
    "large-v3"   # 2.9GB - Best quality
]

def download_models():
    """Download all specified Whisper models"""
    print("=" * 60)
    print("Whisper Model Download Script")
    print("=" * 60)
    print("")
    
    # Get the models directory (local project folder)
    script_dir = Path(__file__).parent
    models_dir = script_dir / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Models will be downloaded to: {models_dir}")
    print("")
    
    for i, model_name in enumerate(MODELS_TO_DOWNLOAD, 1):
        print(f"[{i}/{len(MODELS_TO_DOWNLOAD)}] Downloading '{model_name}' model...")
        print("-" * 60)
        
        try:
            # This will download the model if not already present
            model = whisper.load_model(model_name, download_root=str(models_dir))
            print(f"SUCCESS: '{model_name}' model ready")
            
            # Show model file location
            model_file = models_dir / f"{model_name}.pt"
            if model_file.exists():
                size_mb = model_file.stat().st_size / (1024 * 1024)
                print(f"Location: {model_file}")
                print(f"Size: {size_mb:.1f} MB")
            
        except Exception as e:
            print(f"ERROR: Failed to download '{model_name}' model")
            print(f"Error: {str(e)}")
            return False
        
        print("")
    
    print("=" * 60)
    print("All models downloaded successfully!")
    print("=" * 60)
    print("")
    print("Downloaded models:")
    for model_name in MODELS_TO_DOWNLOAD:
        model_file = models_dir / f"{model_name}.pt"
        if model_file.exists():
            size_mb = model_file.stat().st_size / (1024 * 1024)
            print(f"  - {model_name}: {size_mb:.1f} MB")
    
    total_size = sum(
        (models_dir / f"{m}.pt").stat().st_size 
        for m in MODELS_TO_DOWNLOAD 
        if (models_dir / f"{m}.pt").exists()
    ) / (1024 * 1024)
    
    print("")
    print(f"Total size: {total_size:.1f} MB")
    print(f"Models directory: {models_dir}")
    
    return True

if __name__ == "__main__":
    print("")
    print("This script will download the following Whisper models:")
    for model in MODELS_TO_DOWNLOAD:
        print(f"  - {model}")
    print("")
    print("NOTE: This may take 10-30 minutes depending on your internet speed.")
    print("Total download size: ~3.5 GB")
    print("")
    
    response = input("Continue? (y/n): ").strip().lower()
    if response != 'y':
        print("Download cancelled.")
        sys.exit(0)
    
    print("")
    success = download_models()
    
    if success:
        print("")
        print("You can now build the standalone application with bundled models.")
        sys.exit(0)
    else:
        print("")
        print("Model download failed. Please check your internet connection and try again.")
        sys.exit(1)
