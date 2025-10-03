"""Text to Speech"""
import threading
import tempfile
import os


class TextToSpeech:
    """Class xử lý text to speech"""
    
    def __init__(self):
        self.current_file = None
    
    def generate(self, text, callback=None, language="vi", speed=1.0, engine="gtts"):
        """
        Tạo audio từ text
        
        Args:
            text: Text cần chuyển
            callback: Function(result) được gọi khi hoàn thành
            language: Ngôn ngữ
            speed: Tốc độ (0.5-2.0)
            engine: 'gtts' hoặc 'pyttsx3'
        """
        thread = threading.Thread(
            target=self._generate_thread,
            args=(text, callback, language, speed, engine)
        )
        thread.daemon = True
        thread.start()
    
    def _generate_thread(self, text, callback, language, speed, engine):
        """Thread tạo audio"""
        try:
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
            temp_file.close()
            
            if engine == "gtts":
                from gtts import gTTS
                tts = gTTS(text=text, lang=language, slow=False)
                tts.save(temp_file.name)
                
                # Adjust speed nếu khác 1.0
                if speed != 1.0:
                    from moviepy.editor import AudioFileClip
                    audio = AudioFileClip(temp_file.name)
                    audio = audio.fx(lambda clip: clip.speedx(speed))
                    
                    temp_file2 = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
                    temp_file2.close()
                    audio.write_audiofile(temp_file2.name, logger=None)
                    audio.close()
                    
                    os.remove(temp_file.name)
                    temp_file.name = temp_file2.name
            
            else:  # pyttsx3
                import pyttsx3
                engine_tts = pyttsx3.init()
                rate = engine_tts.getProperty('rate')
                engine_tts.setProperty('rate', int(rate * speed))
                engine_tts.save_to_file(text, temp_file.name)
                engine_tts.runAndWait()
            
            self.current_file = temp_file.name
            
            if callback:
                callback({"success": True, "file": temp_file.name})
                
        except Exception as e:
            if callback:
                callback({"success": False, "error": str(e)})
