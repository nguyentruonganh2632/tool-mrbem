"""
Advanced Text-to-Speech Engine
Hỗ trợ đa nền tảng TTS với giọng nói tự nhiên cho tiếng Việt và tiếng Anh
"""
import threading
import tempfile
import os
import json
import time
from datetime import datetime
import requests
from pathlib import Path


class AdvancedTTS:
    """TTS Engine nâng cao hỗ trợ nhiều provider"""
    
    def __init__(self):
        self.current_file = None
        self.output_dir = Path("d:/Tool/audio_output")
        self.output_dir.mkdir(exist_ok=True)
        
        # Voice configurations
        self.voice_configs = {
            "vi": {
                "gtts": {"lang": "vi", "tld": "com.vn"},
                "azure": {"voice": "vi-VN-HoaiMyNeural", "lang": "vi-VN"},
                "edge": {"voice": "vi-VN-HoaiMyNeural", "rate": "+0%", "pitch": "+0Hz"}
            },
            "en": {
                "gtts": {"lang": "en", "tld": "com"},
                "azure": {"voice": "en-US-AriaNeural", "lang": "en-US"}, 
                "edge": {"voice": "en-US-AriaNeural", "rate": "+0%", "pitch": "+0Hz"}
            }
        }
        
        # Available voices per language
        self.available_voices = {
            "vi": [
                {"id": "vi-VN-HoaiMyNeural", "name": "Hoài My (Nữ)", "gender": "female"},
                {"id": "vi-VN-NamMinhNeural", "name": "Nam Minh (Nam)", "gender": "male"},
            ],
            "en": [
                {"id": "en-US-AriaNeural", "name": "Aria (Female)", "gender": "female"},
                {"id": "en-US-DavisNeural", "name": "Davis (Male)", "gender": "male"},
                {"id": "en-US-JennyNeural", "name": "Jenny (Female)", "gender": "female"},
                {"id": "en-US-GuyNeural", "name": "Guy (Male)", "gender": "male"},
            ]
        }
    
    def get_available_voices(self, language="vi"):
        """Lấy danh sách giọng nói có sẵn cho ngôn ngữ"""
        return self.available_voices.get(language, [])
    
    def get_available_engines(self):
        """Lấy danh sách engines có sẵn"""
        engines = []
        
        # Google TTS (gTTS)
        try:
            import gtts
            engines.append({
                "id": "gtts",
                "name": "Google TTS",
                "icon": "🌐",
                "free": True,
                "quality": "Good",
                "online": True
            })
        except ImportError:
            pass
        
        # Edge TTS (miễn phí, chất lượng cao)
        try:
            import edge_tts
            engines.append({
                "id": "edge",
                "name": "Microsoft Edge TTS", 
                "icon": "🎭",
                "free": True,
                "quality": "Excellent",
                "online": True
            })
        except ImportError:
            pass
        

            
        return engines
    
    def generate_speech(self, text, callback=None, **options):
        """
        Tạo giọng nói từ văn bản
        
        Args:
            text: Văn bản cần chuyển
            callback: Function được gọi khi hoàn thành
            **options: Các tùy chọn:
                - language: "vi" | "en" (default: "vi")
                - engine: "gtts" | "edge" (default: "edge")  
                - voice: voice ID (default: auto)
                - speed: 0.5-2.0 (default: 1.0)
                - pitch: -20 to +20 (default: 0)
                - output_format: "mp3" | "wav" (default: "mp3")
                - custom_filename: tên file tùy chỉnh
        """
        thread = threading.Thread(
            target=self._generate_thread,
            args=(text, callback, options)
        )
        thread.daemon = True
        thread.start()
    
    def _generate_thread(self, text, callback, options):
        """Thread xử lý tạo giọng nói"""
        try:
            # Parse options
            language = options.get("language", "vi")
            engine = options.get("engine", "edge")
            voice = options.get("voice", None)
            speed = options.get("speed", 1.0)
            pitch = options.get("pitch", 0)
            output_format = options.get("output_format", "mp3")
            custom_filename = options.get("custom_filename", None)
            
            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            if custom_filename:
                # Custom filename already has extension handled in UI
                filename = custom_filename
            else:
                filename = f"tts_{language}_{timestamp}.{output_format}"
            
            output_path = self.output_dir / filename
            
            # Generate speech based on engine
            if engine == "edge":
                result_path = self._generate_edge_tts(text, language, voice, speed, pitch, output_path)
            elif engine == "gtts":
                result_path = self._generate_gtts(text, language, speed, output_path)
            else:
                raise ValueError(f"Unsupported engine: {engine}")
            
            self.current_file = result_path
            
            # Callback success
            if callback:
                callback({
                    "success": True,
                    "audio_path": str(result_path),
                    "filename": filename,
                    "engine": engine,
                    "language": language,
                    "duration": self._get_audio_duration(result_path),
                    "size": os.path.getsize(result_path)
                })
                
        except Exception as e:
            print(f"[ERROR] TTS Generation failed: {e}")
            if callback:
                callback({
                    "success": False,
                    "error": str(e)
                })
    
    def _generate_edge_tts(self, text, language, voice, speed, pitch, output_path):
        """Tạo giọng nói bằng Microsoft Edge TTS"""
        import edge_tts
        import asyncio
        
        # Select voice if not specified
        if not voice:
            voice = self.voice_configs[language]["edge"]["voice"]
        
        # Adjust speed and pitch
        rate_adjust = f"+{int((speed - 1.0) * 50)}%" if speed >= 1.0 else f"{int((speed - 1.0) * 50)}%"
        pitch_adjust = f"+{pitch}Hz" if pitch >= 0 else f"{pitch}Hz"
        
        async def generate():
            communicate = edge_tts.Communicate(
                text=text,
                voice=voice,
                rate=rate_adjust,
                pitch=pitch_adjust
            )
            
            with open(output_path, "wb") as f:
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
        
        # Run async function
        asyncio.run(generate())
        return output_path
    
    def _generate_gtts(self, text, language, speed, output_path):
        """Tạo giọng nói bằng Google TTS"""
        from gtts import gTTS
        
        config = self.voice_configs[language]["gtts"]
        
        tts = gTTS(
            text=text,
            lang=config["lang"],
            tld=config["tld"],
            slow=(speed < 0.8)
        )
        
        # Save to temporary file first
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        temp_file.close()
        
        tts.save(temp_file.name)
        
        # Adjust speed if needed
        if abs(speed - 1.0) > 0.1:
            try:
                from pydub import AudioSegment
                from pydub.playback import play
                
                audio = AudioSegment.from_mp3(temp_file.name)
                
                # Change speed
                if speed != 1.0:
                    # Change frame rate to adjust speed
                    new_frame_rate = int(audio.frame_rate * speed)
                    audio = audio._spawn(audio.raw_data, overrides={"frame_rate": new_frame_rate})
                    audio = audio.set_frame_rate(audio.frame_rate)
                
                audio.export(output_path, format="mp3")
                os.remove(temp_file.name)
            except ImportError:
                # If pydub not available, use original file
                import shutil
                shutil.move(temp_file.name, output_path)
        else:
            import shutil
            shutil.move(temp_file.name, output_path)
        
        return output_path
    

    
    def _get_audio_duration(self, file_path):
        """Lấy độ dài audio file"""
        try:
            from mutagen.mp3 import MP3
            audio = MP3(file_path)
            return audio.info.length
        except:
            return 0
    
    def play_audio(self, file_path):
        """Phát audio file"""
        try:
            import pygame
            pygame.mixer.init()
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
            return True
        except ImportError:
            try:
                import playsound
                playsound.playsound(file_path)
                return True
            except:
                # Fallback: open with default system player
                os.startfile(file_path)
                return True
        except Exception as e:
            print(f"[ERROR] Cannot play audio: {e}")
            return False
    
    def get_output_directory(self):
        """Lấy thư mục output"""
        return str(self.output_dir)
    
    def clear_cache(self):
        """Xóa cache files cũ"""
        try:
            for file in self.output_dir.glob("tts_*"):
                if file.is_file() and file.stat().st_mtime < time.time() - 86400:  # 24h
                    file.unlink()
            return True
        except Exception as e:
            print(f"[ERROR] Clear cache failed: {e}")
            return False