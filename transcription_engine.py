"""
Transcription Engine Module
Handles audio extraction and speech-to-text transcription
"""

import whisper
import ffmpeg
import os
import re
import sys
from pathlib import Path


class TranscriptionEngine:
    def __init__(self):
        self.model = None
        self.current_model_name = None
        self.bundled_models_dir = self._get_bundled_models_dir()
    
    def _get_bundled_models_dir(self):
        """Get the directory where bundled models are stored"""
        # First check local models directory
        script_dir = Path(__file__).parent
        local_models_dir = script_dir / "models"
        if local_models_dir.exists():
            return local_models_dir
            
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            base_path = Path(sys._MEIPASS)
            models_dir = base_path / 'whisper_models'
            if models_dir.exists():
                return models_dir
        
        # Fallback to default cache directory
        return Path.home() / ".cache" / "whisper"
    
    def _get_model_path(self, model_name):
        """Get the path to a specific model file"""
        model_file = f"{model_name}.pt"
        
        # Check local models directory first
        script_dir = Path(__file__).parent
        local_path = script_dir / "models" / model_file
        if local_path.exists():
            return str(local_path)
        
        # Check bundled models (for compiled version)
        bundled_path = self.bundled_models_dir / model_file
        if bundled_path.exists():
            return str(bundled_path)
        
        # Check default cache directory
        cache_path = Path.home() / ".cache" / "whisper" / model_file
        if cache_path.exists():
            return str(cache_path)
        
        return None
    
    def extract_audio(self, video_path, output_audio_path=None):
        """
        Extract audio track from video file using FFmpeg.
        
        Args:
            video_path: Path to the video file
            output_audio_path: Optional custom output path
        
        Returns:
            Path to the extracted audio file or None on failure
        """
        if output_audio_path is None:
            # Create temp audio file in the same directory as the video
            video_dir = os.path.dirname(video_path)
            output_audio_path = os.path.join(video_dir, "_temp_audio_extract.wav")
        
        try:
            (
                ffmpeg
                .input(video_path)
                .output(output_audio_path, format='wav', ac=1, ar='16000')
                .overwrite_output()
                .run(quiet=True, capture_stdout=True, capture_stderr=True)
            )
            return output_audio_path
        except ffmpeg.Error as e:
            print(f"FFmpeg error: {e.stderr.decode() if e.stderr else str(e)}")
            return None
        except Exception as e:
            print(f"Error extracting audio: {str(e)}")
            return None
    
    def transcribe_audio(self, audio_path, model_name="base"):
        """
        Transcribe audio file using OpenAI Whisper.
        
        Args:
            audio_path: Path to the audio file
            model_name: Whisper model to use (tiny, base, small, medium, large-v3)
        
        Returns:
            Transcribed text or None on failure
        """
        try:
            # Load model only if not already loaded or if different model requested
            if self.model is None or self.current_model_name != model_name:
                print(f"Loading Whisper model: {model_name}")
                
                # Check if model is bundled
                model_path = self._get_model_path(model_name)
                
                if model_path:
                    # Load from bundled/cached location
                    print(f"Loading model from: {model_path}")
                    # Load the model file directly without downloading
                    self.model = whisper.load_model(
                        model_path,
                        download_root=str(self.bundled_models_dir)
                    )
                else:
                    # Fallback: download if not bundled (development mode)
                    print(f"Model not found in bundle, downloading...")
                    self.model = whisper.load_model(model_name)
                
                self.current_model_name = model_name
            
            # Transcribe with language auto-detection
            result = self.model.transcribe(
                audio_path,
                language=None,  # Auto-detect language
                task="transcribe"
            )
            
            text = result["text"].strip()
            return text
        
        except Exception as e:
            print(f"Error transcribing audio: {str(e)}")
            return None
    
    def sanitize_filename(self, text, max_length=50):
        """
        Create a safe filename from text by removing invalid characters.
        
        Args:
            text: Text to convert to filename
            max_length: Maximum length of the filename
        
        Returns:
            Sanitized filename string
        """
        # Remove invalid filename characters
        text = re.sub(r'[<>:"/\\|?*]', '', text)
        
        # Replace multiple spaces with single space
        text = re.sub(r'\s+', ' ', text)
        
        # Remove leading/trailing spaces
        text = text.strip()
        
        # Limit length
        if len(text) > max_length:
            text = text[:max_length].rsplit(' ', 1)[0]  # Break at last space
        
        return text
    
    def get_filename_from_transcript(self, transcript, max_words=8):
        """
        Extract first few words from transcript to create filename.
        
        Args:
            transcript: Full transcript text
            max_words: Maximum number of words to use
        
        Returns:
            Sanitized filename prefix
        """
        # Get first few words
        words = transcript.split()[:max_words]
        prefix = ' '.join(words)
        
        # Sanitize for filename
        filename = self.sanitize_filename(prefix)
        
        # Fallback if empty
        if not filename:
            filename = "transcription"
        
        return filename
    
    def save_files(self, video_path, temp_audio_path, transcript):
        """
        Save audio and transcript files with meaningful names based on transcript.
        
        Args:
            video_path: Original video file path
            temp_audio_path: Temporary audio file path
            transcript: Transcribed text
        
        Returns:
            Tuple of (audio_filename, text_filename)
        """
        video_dir = os.path.dirname(video_path)
        
        # Create filename from first few words of transcript
        base_name = self.get_filename_from_transcript(transcript)
        
        # Ensure unique filenames
        audio_path = os.path.join(video_dir, f"{base_name}_audio.wav")
        text_path = os.path.join(video_dir, f"{base_name}_transcript.txt")
        
        # Handle duplicate filenames
        counter = 1
        while os.path.exists(audio_path) or os.path.exists(text_path):
            audio_path = os.path.join(video_dir, f"{base_name}_audio_{counter}.wav")
            text_path = os.path.join(video_dir, f"{base_name}_transcript_{counter}.txt")
            counter += 1
        
        # Move/rename temp audio file
        try:
            if os.path.exists(temp_audio_path):
                os.rename(temp_audio_path, audio_path)
        except Exception as e:
            print(f"Error saving audio file: {e}")
            audio_path = temp_audio_path  # Keep temp name if rename fails
        
        # Save transcript
        try:
            with open(text_path, "w", encoding="utf-8") as f:
                f.write(transcript)
        except Exception as e:
            print(f"Error saving transcript: {e}")
            raise
        
        return (os.path.basename(audio_path), os.path.basename(text_path))
    
    def cleanup_temp_files(self, *file_paths):
        """
        Remove temporary files.
        
        Args:
            *file_paths: Variable number of file paths to delete
        """
        for file_path in file_paths:
            try:
                if file_path and os.path.exists(file_path):
                    os.remove(file_path)
            except Exception as e:
                print(f"Warning: Could not delete temp file {file_path}: {e}")
