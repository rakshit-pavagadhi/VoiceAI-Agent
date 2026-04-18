import whisper
import os
import torch

class STTHandler:
    def __init__(self, model_size="tiny"):
        print(f"Loading Whisper model: {model_size}...")
        # Force CPU if optimized for CPU
        self.device = "cpu"
        self.model = whisper.load_model(model_size, device=self.device)
        print("Model loaded successfully.")

    def transcribe(self, audio_path):
        """Transcribes an audio file and returns the text."""
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        print(f"Transcribing {audio_path}...")
        result = self.model.transcribe(audio_path, fp16=False) # fp16=False for CPU stability
        return result["text"].strip()

if __name__ == "__main__":
    # Quick test if run directly
    # handler = STTHandler()
    # print(handler.transcribe("path/to/test.wav"))
    pass
