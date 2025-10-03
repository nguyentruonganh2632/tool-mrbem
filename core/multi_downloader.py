"""
Multi-platform Video Downloader
Hỗ trợ: TikTok, Instagram, Facebook, Douyin, YouTube Shorts
Sử dụng yt-dlp để tải video chất lượng cao
"""
import os
import re
import threading
from pathlib import Path


class MultiPlatformDownloader:
    """Tải video từ nhiều nền tảng"""
    
    def __init__(self):
        self.download_folder = Path("downloads")
        self.download_folder.mkdir(exist_ok=True)
    
    def detect_platform(self, url):
        """Phát hiện nền tảng từ URL"""
        patterns = {
            'tiktok': [
                r'tiktok\.com',
                r'vm\.tiktok\.com',
                r'vt\.tiktok\.com',
            ],
            'instagram': [
                r'instagram\.com',
                r'instagr\.am',
            ],
            'facebook': [
                r'facebook\.com',
                r'fb\.watch',
                r'fb\.com',
            ],
            'douyin': [
                r'douyin\.com',
                r'iesdouyin\.com',
            ],
            'youtube': [
                r'youtube\.com/shorts',
                r'youtu\.be',
            ]
        }
        
        for platform, platform_patterns in patterns.items():
            if any(re.search(pattern, url, re.IGNORECASE) for pattern in platform_patterns):
                return platform
        
        return 'unknown'
    
    def is_valid_url(self, url):
        """Kiểm tra URL hợp lệ"""
        platform = self.detect_platform(url)
        return platform != 'unknown'
    
    def download(self, url, quality='best', callback=None, custom_filename=None):
        """
        Tải video
        quality: 'best' (gốc), 'high', 'medium', 'low'
        custom_filename: Tên file tùy chỉnh (không bao gồm extension)
        """
        def _download_thread():
            try:
                platform = self.detect_platform(url)
                
                if platform == 'unknown':
                    if callback:
                        callback({
                            "success": False,
                            "error": "URL không hợp lệ hoặc nền tảng không được hỗ trợ!"
                        })
                    return
                
                # Import yt-dlp
                try:
                    import yt_dlp
                except ImportError:
                    if callback:
                        callback({
                            "success": False,
                            "error": "Chưa cài đặt yt-dlp!\nChạy lệnh: pip install yt-dlp"
                        })
                    return
                
                # Quality format
                format_map = {
                    'best': 'bestvideo+bestaudio/best',
                    'high': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
                    'medium': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
                    'low': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
                }
                
                # Output template với platform và custom filename
                if custom_filename:
                    # Kiểm tra file trùng và thêm số thứ tự
                    base_filename = custom_filename
                    counter = 1
                    while True:
                        test_path = self.download_folder / f'{base_filename}.mp4'
                        if not test_path.exists():
                            output_template = str(self.download_folder / f'{base_filename}.%(ext)s')
                            break
                        counter += 1
                        base_filename = f"Lần {counter} {custom_filename}"
                else:
                    output_template = str(self.download_folder / f'{platform}_%(title)s.%(ext)s')
                
                # Ffmpeg location
                ffmpeg_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                                          'bin', 'ffmpeg-master-latest-win64-gpl', 'bin', 'ffmpeg.exe')
                
                # Check ffmpeg availability
                if not os.path.exists(ffmpeg_path):
                    if callback:
                        callback({
                            "success": False,
                            "error": "Không tìm thấy FFmpeg!\n\nVui lòng tải FFmpeg và đặt vào thư mục:\nbin\\ffmpeg-master-latest-win64-gpl\\bin\\ffmpeg.exe"
                        })
                    return
                
                # Configure yt-dlp
                ydl_opts = {
                    'format': format_map.get(quality, 'best'),
                    'outtmpl': output_template,
                    'quiet': False,
                    'no_warnings': False,
                    'extract_flat': False,
                    'merge_output_format': 'mp4',
                    # Ffmpeg
                    'ffmpeg_location': ffmpeg_path if os.path.exists(ffmpeg_path) else None,
                    # Cookies
                    'cookiefile': 'cookies.json' if os.path.exists('cookies.json') else None,
                    # Platform specific
                    'age_limit': None,
                    'geo_bypass': True,
                    # Progress hook
                    'progress_hooks': [lambda d: self._progress_hook(d, callback)],
                }
                
                # Platform-specific options
                if platform == 'instagram':
                    ydl_opts['http_headers'] = {
                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                    }
                elif platform == 'facebook':
                    ydl_opts['format'] = 'best'
                
                # Download
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    
                    if info:
                        filename = ydl.prepare_filename(info)
                        
                        # Get file size
                        file_size = 0
                        if os.path.exists(filename):
                            file_size = os.path.getsize(filename)
                        
                        if callback:
                            callback({
                                "success": True,
                                "data": {
                                    "platform": platform.upper(),
                                    "title": info.get('title', 'Unknown'),
                                    "author": info.get('uploader', 'Unknown'),
                                    "filename": filename,
                                    "size": f"{file_size / (1024*1024):.2f} MB",
                                    "duration": info.get('duration', 0),
                                    "views": info.get('view_count', 0),
                                    "likes": info.get('like_count', 0),
                                    "resolution": f"{info.get('width', 0)}x{info.get('height', 0)}",
                                    "fps": info.get('fps', 0),
                                }
                            })
                    else:
                        if callback:
                            callback({
                                "success": False,
                                "error": "Không thể tải video. Vui lòng kiểm tra URL hoặc cookies."
                            })
                
            except Exception as e:
                if callback:
                    error_msg = str(e)
                    # Friendly error messages
                    if "Private video" in error_msg:
                        error_msg = "Video riêng tư! Cần đăng nhập hoặc cung cấp cookies."
                    elif "Video unavailable" in error_msg:
                        error_msg = "Video không khả dụng hoặc đã bị xóa."
                    elif "Login required" in error_msg:
                        error_msg = "Cần đăng nhập! Vui lòng cung cấp cookies."
                    
                    callback({"success": False, "error": f"Lỗi: {error_msg}"})
        
        # Start download thread
        thread = threading.Thread(target=_download_thread, daemon=True)
        thread.start()
        
        return {"success": True, "message": "Đang tải xuống..."}
    
    def _progress_hook(self, d, callback):
        """Hook để báo tiến độ"""
        if callback and d['status'] == 'downloading':
            percent = d.get('_percent_str', '0%')
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            
            callback({
                "success": True,
                "progress": True,
                "data": {
                    "percent": percent,
                    "speed": speed,
                    "eta": eta
                }
            })
    
    def get_video_info(self, url):
        """Lấy thông tin video không tải"""
        try:
            import yt_dlp
            
            platform = self.detect_platform(url)
            
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'extract_flat': False,
                'skip_download': True,
                'cookiefile': 'cookies.json' if os.path.exists('cookies.json') else None,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                if info:
                    return {
                        "success": True,
                        "data": {
                            "platform": platform.upper(),
                            "title": info.get('title', 'Unknown'),
                            "author": info.get('uploader', 'Unknown'),
                            "duration": info.get('duration', 0),
                            "views": info.get('view_count', 0),
                            "likes": info.get('like_count', 0),
                            "description": info.get('description', '')[:300],
                            "resolution": f"{info.get('width', 0)}x{info.get('height', 0)}",
                            "fps": info.get('fps', 0),
                            "upload_date": info.get('upload_date', 'Unknown'),
                        }
                    }
        except Exception as e:
            return {"success": False, "error": str(e)}
        
        return {"success": False, "error": "Không thể lấy thông tin"}
    
    def get_available_formats(self, url):
        """Lấy danh sách các format có sẵn"""
        try:
            import yt_dlp
            
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'listformats': True,
                'cookiefile': 'cookies.json' if os.path.exists('cookies.json') else None,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                if info and 'formats' in info:
                    formats = []
                    for f in info['formats']:
                        formats.append({
                            'format_id': f.get('format_id'),
                            'ext': f.get('ext'),
                            'resolution': f"{f.get('width', 0)}x{f.get('height', 0)}",
                            'filesize': f.get('filesize', 0),
                        })
                    
                    return {"success": True, "formats": formats}
        except Exception as e:
            return {"success": False, "error": str(e)}
        
        return {"success": False, "error": "Không thể lấy danh sách format"}
