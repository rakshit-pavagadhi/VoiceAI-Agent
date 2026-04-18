import pyttsx3
import threading

class TTSHandler:
    def __init__(self, rate=175, volume=1.0):
        """Initializes the TTS settings."""
        self.rate = rate
        self.volume = volume

    def speak(self, text):
        """Speaks the provided text in a fresh, dedicated thread."""
        if not text:
            return

        def _speak_thread():
            try:
                # Initialize engine INSIDE the thread (critical for pyttsx3 stability)
                engine = pyttsx3.init()
                engine.setProperty('rate', self.rate)
                engine.setProperty('volume', self.volume)
                
                voices = engine.getProperty('voices')
                if len(voices) > 1:
                    engine.setProperty('voice', voices[1].id)
                
                engine.say(text)
                engine.runAndWait()
                # Cleanup
                engine.stop()
                del engine
            except Exception as e:
                print(f"TTS Thread Error: {e}")

        # Start speech asynchronously
        thread = threading.Thread(target=_speak_thread, daemon=True)
        thread.start()

if __name__ == "__main__":
    pass
