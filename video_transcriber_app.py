"""
Video Transcriber Desktop Application
A standalone Windows GUI app for video transcription using OpenAI Whisper
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import sys
from pathlib import Path
from PIL import Image, ImageTk
from transcription_engine import TranscriptionEngine


class VideoTranscriberApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voxa Transcriber - AI Speech to Text")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Set app icon if available
        try:
            icon_path = self.resource_path("voxa.ico")
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except:
            pass
        
        # Variables
        self.video_path = tk.StringVar()
        self.status_text = tk.StringVar(value="Ready to transcribe video files")
        self.progress_value = tk.DoubleVar()
        self.is_processing = False
        
        # Initialize transcription engine
        self.engine = TranscriptionEngine()
        
        # Setup UI
        self.setup_ui()
        
        # Center window
        self.center_window()
    
    def resource_path(self, relative_path):
        """Get absolute path to resource, works for dev and for PyInstaller"""
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Logo and Title
        logo_frame = ttk.Frame(main_frame)
        logo_frame.grid(row=0, column=0, pady=(0, 20))
        
        try:
            # Load and display Voxa logo
            logo_path = self.resource_path("voxa_logo.png")
            if os.path.exists(logo_path):
                logo_image = Image.open(logo_path)
                # Resize logo to reasonable size (adjust height as needed)
                logo_height = 60
                aspect_ratio = logo_image.width / logo_image.height
                logo_width = int(logo_height * aspect_ratio)
                logo_image = logo_image.resize((logo_width, logo_height), Image.LANCZOS)
                self.logo_photo = ImageTk.PhotoImage(logo_image)
                
                logo_label = ttk.Label(logo_frame, image=self.logo_photo)
                logo_label.grid(row=0, column=0, padx=(0, 10))
        except Exception as e:
            print(f"Could not load logo: {e}")
        
        # Title text next to logo
        title_label = ttk.Label(
            logo_frame, 
            text="Transcriber", 
            font=("Segoe UI", 20, "bold")
        )
        title_label.grid(row=0, column=1)
        
        # File selection frame
        file_frame = ttk.LabelFrame(main_frame, text="Select Video File", padding="10")
        file_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        file_frame.columnconfigure(0, weight=1)
        
        # File path display
        self.path_entry = ttk.Entry(
            file_frame, 
            textvariable=self.video_path, 
            state="readonly",
            font=("Segoe UI", 10)
        )
        self.path_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Browse button
        self.browse_btn = ttk.Button(
            file_frame, 
            text="Browse...", 
            command=self.browse_file,
            width=15
        )
        self.browse_btn.grid(row=0, column=1)
        
        # Model selection frame
        model_frame = ttk.LabelFrame(main_frame, text="Whisper Model", padding="10")
        model_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Model selection
        model_label = ttk.Label(model_frame, text="Select transcription quality:")
        model_label.grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        
        self.model_var = tk.StringVar(value="base")
        models = [
            ("Base - Good Quality (142MB)", "base"),
            ("Small - Better Quality (466MB)", "small"),
            ("Large-v3 - Best Quality (2.9GB)", "large-v3")
        ]
        
        model_combo = ttk.Combobox(
            model_frame, 
            textvariable=self.model_var,
            values=[m[0] for m in models],
            state="readonly",
            width=35
        )
        model_combo.grid(row=0, column=1, sticky=tk.W)
        model_combo.current(0)  # Default to "base"
        
        # Store model mapping
        self.model_map = {m[0]: m[1] for m in models}
        
        # Action buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, pady=(0, 20))
        
        # Transcribe button
        self.transcribe_btn = ttk.Button(
            button_frame,
            text="🎤 Start Transcription",
            command=self.start_transcription,
            width=25
        )
        self.transcribe_btn.grid(row=0, column=0, padx=5)
        
        # Clear button
        self.clear_btn = ttk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_all,
            width=15
        )
        self.clear_btn.grid(row=0, column=1, padx=5)
        
        # Output frame
        output_frame = ttk.LabelFrame(main_frame, text="Transcription Output", padding="10")
        output_frame.grid(row=4, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 20))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        # Output text area
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            width=70,
            height=15,
            font=("Segoe UI", 10),
            state="disabled"
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Progress frame
        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(row=5, column=0, sticky=(tk.W, tk.E))
        progress_frame.columnconfigure(0, weight=1)
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_value,
            mode="determinate",
            length=300
        )
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Status label
        status_label = ttk.Label(
            progress_frame,
            textvariable=self.status_text,
            font=("Segoe UI", 9),
            foreground="gray"
        )
        status_label.grid(row=1, column=0, sticky=tk.W)
        
        # Footer
        footer_label = ttk.Label(
            main_frame,
            text="Powered by OpenAI Whisper | All models bundled - works offline | Supports 99+ languages",
            font=("Segoe UI", 8),
            foreground="gray"
        )
        footer_label.grid(row=6, column=0, pady=(10, 0))
    
    def browse_file(self):
        """Open file browser to select video file"""
        if self.is_processing:
            messagebox.showwarning("Processing", "Please wait for current transcription to complete.")
            return
        
        filetypes = [
            ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv *.flv *.webm"),
            ("All files", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="Select a video file",
            filetypes=filetypes
        )
        
        if filename:
            self.video_path.set(filename)
            self.log_output(f"Selected: {os.path.basename(filename)}\n")
    
    def get_selected_model(self):
        """Get the actual model name from the selected option"""
        selected = self.model_var.get()
        return self.model_map.get(selected, "base")
    
    def start_transcription(self):
        """Start the transcription process in a separate thread"""
        if self.is_processing:
            messagebox.showwarning("Processing", "Transcription already in progress.")
            return
        
        video_file = self.video_path.get()
        
        if not video_file:
            messagebox.showerror("No File", "Please select a video file first.")
            return
        
        if not os.path.exists(video_file):
            messagebox.showerror("File Not Found", "The selected video file does not exist.")
            return
        
        # Start processing
        self.is_processing = True
        self.disable_controls()
        self.clear_output()
        self.progress_value.set(0)
        
        # Run in separate thread to keep UI responsive
        thread = threading.Thread(target=self.transcribe_video, daemon=True)
        thread.start()
    
    def transcribe_video(self):
        """Transcribe the video in a separate thread"""
        video_file = self.video_path.get()
        model_name = self.get_selected_model()
        
        try:
            self.update_status("Loading Whisper model...")
            self.update_progress(10)
            self.log_output(f"Model: {model_name}\n")
            
            # Extract audio
            self.update_status("Extracting audio from video...")
            self.update_progress(20)
            self.log_output("Extracting audio...\n")
            
            audio_path = self.engine.extract_audio(video_file)
            if not audio_path:
                raise Exception("Failed to extract audio from video")
            
            self.update_progress(40)
            self.log_output(f"Audio extracted successfully\n")
            
            # Transcribe
            self.update_status("Transcribing audio (this may take a few minutes)...")
            self.update_progress(50)
            self.log_output("Transcribing audio...\n\n")
            
            transcript = self.engine.transcribe_audio(audio_path, model_name)
            if not transcript:
                raise Exception("Transcription failed")
            
            self.update_progress(80)
            self.log_output(f"TRANSCRIPT:\n{'-'*60}\n")
            self.log_output(f"{transcript}\n")
            self.log_output(f"{'-'*60}\n\n")
            
            # Save files with meaningful names
            self.update_status("Saving files...")
            self.update_progress(90)
            
            audio_filename, text_filename = self.engine.save_files(
                video_file, audio_path, transcript
            )
            
            self.update_progress(100)
            self.update_status("Transcription completed successfully!")
            
            self.log_output(f"✅ Files saved:\n")
            self.log_output(f"   📄 {text_filename}\n")
            self.log_output(f"   🎵 {audio_filename}\n")
            
            messagebox.showinfo(
                "Success",
                f"Transcription completed!\n\nFiles saved:\n• {text_filename}\n• {audio_filename}"
            )
            
        except Exception as e:
            self.update_status(f"Error: {str(e)}")
            self.log_output(f"\n❌ ERROR: {str(e)}\n")
            messagebox.showerror("Error", f"Transcription failed:\n{str(e)}")
        
        finally:
            self.is_processing = False
            self.enable_controls()
    
    def clear_all(self):
        """Clear all fields and reset"""
        if self.is_processing:
            messagebox.showwarning("Processing", "Cannot clear while processing.")
            return
        
        self.video_path.set("")
        self.clear_output()
        self.progress_value.set(0)
        self.status_text.set("Ready to transcribe video files")
    
    def clear_output(self):
        """Clear the output text area"""
        self.output_text.config(state="normal")
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state="disabled")
    
    def log_output(self, message):
        """Add message to output text area"""
        self.output_text.config(state="normal")
        self.output_text.insert(tk.END, message)
        self.output_text.see(tk.END)
        self.output_text.config(state="disabled")
        self.root.update_idletasks()
    
    def update_status(self, message):
        """Update status label"""
        self.status_text.set(message)
        self.root.update_idletasks()
    
    def update_progress(self, value):
        """Update progress bar"""
        self.progress_value.set(value)
        self.root.update_idletasks()
    
    def disable_controls(self):
        """Disable controls during processing"""
        self.browse_btn.config(state="disabled")
        self.transcribe_btn.config(state="disabled")
        self.clear_btn.config(state="disabled")
    
    def enable_controls(self):
        """Enable controls after processing"""
        self.browse_btn.config(state="normal")
        self.transcribe_btn.config(state="normal")
        self.clear_btn.config(state="normal")


def main():
    root = tk.Tk()
    app = VideoTranscriberApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
