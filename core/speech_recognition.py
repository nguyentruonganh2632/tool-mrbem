"""
Speech Recognizer - Nhận diện giọng nói
"""
import threading


class SpeechRecognizer:
    """Class xử lý nhận diện giọng nói"""
    
    def __init__(self):
        self.is_recording = False
        self.recognizer = None
    
    def start_recording(self, callback=None, language="vi-VN", timeout=10):
        """
        Bắt đầu thu âm và nhận diện
        
        Args:
            callback: Function(text) được gọi khi nhận diện xong
            language: Ngôn ngữ nhận diện
            timeout: Timeout giây
        """
        if self.is_recording:
            return
        
        self.is_recording = True
        thread = threading.Thread(
            target=self._record_thread,
            args=(callback, language, timeout)
        )
        thread.daemon = True
        thread.start()
    
    def _record_thread(self, callback, language, timeout):
        """Thread xử lý recording"""
        try:
            import speech_recognition as sr
            
            if self.recognizer is None:
                self.recognizer = sr.Recognizer()
            
            with sr.Microphone() as source:
                # Điều chỉnh noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Lắng nghe
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=30)
                
                # Nhận diện
                text = self.recognizer.recognize_google(audio, language=language)
                
                if callback:
                    callback({"success": True, "text": text})
                    
        except sr.WaitTimeoutError:
            if callback:
                callback({"success": False, "error": "Timeout - Không phát hiện giọng nói"})
        except sr.UnknownValueError:
            if callback:
                callback({"success": False, "error": "Không thể nhận diện giọng nói"})
        except sr.RequestError as e:
            if callback:
                callback({"success": False, "error": f"Lỗi API: {str(e)}"})
        except ImportError:
            if callback:
                callback({"success": False, "error": "Cần cài đặt: pip install SpeechRecognition pyaudio"})
        except Exception as e:
            if callback:
                callback({"success": False, "error": f"Lỗi: {str(e)}"})
        finally:
            self.is_recording = False
    
    def stop_recording(self):
        """Dừng recording"""
        self.is_recording = False
