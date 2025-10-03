# 🎬 Chi Tiết Chất Lượng Video - TikTok Studio Tool

## ✅ Chức Năng Chọn Chất Lượng HOẠT ĐỘNG THỰC TẾ

Không phải chỉ là giao diện hiển thị! Chất lượng được truyền vào **yt-dlp** và thực sự ảnh hưởng đến video tải xuống.

---

## 🎯 Độ Phân Giải Chi Tiết

### 📊 Bảng Chất Lượng

| Chất Lượng | Độ Phân Giải | Format String yt-dlp | Mô Tả |
|-----------|-------------|---------------------|-------|
| 🔥 **Gốc** | Tối đa có thể | `bestvideo+bestaudio/best` | Video + audio chất lượng cao nhất |
| ⭐ **Cao** | ≤ 1080p (Full HD) | `bestvideo[height<=1080]+bestaudio/best[height<=1080]` | 1920x1080 hoặc thấp hơn |
| 💚 **Trung** | ≤ 720p (HD) | `bestvideo[height<=720]+bestaudio/best[height<=720]` | 1280x720 hoặc thấp hơn |
| 💙 **Thấp** | ≤ 480p (SD) | `bestvideo[height<=480]+bestaudio/best[height<=480]` | 854x480 hoặc thấp hơn |

---

## 🔧 Cách Hoạt Động

### 1. User Chọn Chất Lượng trong UI
```python
# ui/pages/downloader_page.py
self.quality_var = tk.StringVar(value="best")  # Mặc định: Gốc

qualities = [
    ("🔥 Gốc", "best"),
    ("⭐ Cao", "high"),
    ("💚 Trung", "medium"),
    ("💙 Thấp", "low")
]
```

### 2. Truyền vào Multi Downloader
```python
# Khi click "Tải Xuống"
self.downloader.download(
    url, 
    quality=self.quality_var.get(),  # ← GIÁ TRỊ THỰC: best/high/medium/low
    callback=callback,
    custom_filename=custom_filename
)
```

### 3. Mapping sang Format String
```python
# core/multi_downloader.py
format_map = {
    'best': 'bestvideo+bestaudio/best',
    'high': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
    'medium': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
    'low': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
}
```

### 4. Truyền vào yt-dlp
```python
ydl_opts = {
    'format': format_map.get(quality, 'best'),  # ← Dùng format string này
    'outtmpl': output_template,
    'merge_output_format': 'mp4',
    'ffmpeg_location': ffmpeg_path,
    # ... other options
}
```

---

## ✅ Có Dùng yt-dlp Không?

### ĐÚNG! App dùng **yt-dlp** 100%

**yt-dlp** là:
- Fork của youtube-dl (mạnh hơn, nhanh hơn)
- Hỗ trợ 1000+ websites
- Tự động merge video + audio
- Hỗ trợ nhiều format và chất lượng

**Cài đặt:**
```bash
pip install yt-dlp
```

**Import trong code:**
```python
# core/multi_downloader.py
import yt_dlp

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=True)
```

---

## 📐 Độ Phân Giải Thực Tế

### TikTok:
- **Gốc**: Thường 720p - 1080p (tùy video gốc)
- **Cao**: 1080p (nếu có)
- **Trung**: 720p
- **Thấp**: 480p

### Instagram Reels:
- **Gốc**: Thường 1080x1920 (vertical)
- **Cao**: 1080x1920
- **Trung**: 720x1280
- **Thấp**: 480x854

### YouTube Shorts:
- **Gốc**: Có thể lên đến 4K (2160p)
- **Cao**: 1080p
- **Trung**: 720p
- **Thấp**: 480p

### Facebook Reels:
- **Gốc**: Thường 720p - 1080p
- **Cao**: 1080p (nếu có)
- **Trung**: 720p
- **Thấp**: 480p

### Douyin:
- **Gốc**: Tương tự TikTok (720p - 1080p)
- **Cao**: 1080p
- **Trung**: 720p
- **Thấp**: 480p

---

## 🎬 Format Video Tải Xuống

### Video Format:
- **Extension**: `.mp4`
- **Codec**: H.264/H.265 (tùy source)
- **Audio**: AAC

### Merge Process:
```
Video Stream (no audio) + Audio Stream (no video)
              ↓ ffmpeg
         Complete MP4 file
```

---

## 🔍 Kiểm Tra Chất Lượng

### Xem thông tin video đã tải:
```bash
# Windows PowerShell
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,codec_name "downloads/video.mp4"
```

### Hoặc click chuột phải → Properties → Details:
- Frame width: 1920 (1080p) / 1280 (720p) / 854 (480p)
- Frame height: 1080 / 720 / 480
- Data rate: Cao hơn = chất lượng tốt hơn

---

## ⚙️ Cấu Hình yt-dlp Đầy Đủ

```python
ydl_opts = {
    # Format theo chất lượng
    'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
    
    # Output template
    'outtmpl': 'downloads/video_%(title)s.%(ext)s',
    
    # Merge thành MP4
    'merge_output_format': 'mp4',
    
    # FFmpeg location
    'ffmpeg_location': 'bin/ffmpeg-master-latest-win64-gpl/bin/ffmpeg.exe',
    
    # Cookies (cho video private/login)
    'cookiefile': 'cookies.json',
    
    # Other options
    'quiet': False,              # Show output
    'no_warnings': False,        # Show warnings
    'extract_flat': False,       # Download video, not just info
    'geo_bypass': True,          # Bypass geo restrictions
    'age_limit': None,           # No age limit
    
    # Progress callback
    'progress_hooks': [progress_callback],
}
```

---

## 📊 Ví Dụ Thực Tế

### Tải video TikTok 1080p:
```
User chọn: ⭐ Cao (high)
↓
Format string: bestvideo[height<=1080]+bestaudio/best[height<=1080]
↓
yt-dlp tìm:
  - Video stream: 1080p (hoặc thấp hơn nếu không có)
  - Audio stream: Best quality
↓
FFmpeg merge: video.mp4 (1920x1080)
↓
Lưu vào: downloads/tiktok_video_title.mp4
```

### Tải Instagram Reel 720p:
```
User chọn: 💚 Trung (medium)
↓
Format string: bestvideo[height<=720]+bestaudio/best[height<=720]
↓
yt-dlp tìm:
  - Video stream: 720p (hoặc thấp hơn)
  - Audio stream: Best quality
↓
FFmpeg merge: video.mp4 (1280x720)
↓
Lưu vào: downloads/instagram_reel_title.mp4
```

---

## 🎯 Tóm Tắt

### ✅ Có thực sự hoạt động?
**CÓ!** Chất lượng được truyền đầy đủ qua:
1. UI (RadioButton) → `quality_var.get()`
2. Downloader Page → `download(quality=...)`
3. Multi Downloader → `format_map[quality]`
4. yt-dlp → Download với format string tương ứng

### ✅ Có dùng yt-dlp?
**CÓ!** 100% dùng yt-dlp để:
- Phát hiện video/audio streams
- Download các streams riêng biệt
- Merge bằng ffmpeg

### 📐 Độ phân giải?
- **Gốc (best)**: Tối đa có thể (có thể lên 4K cho YouTube)
- **Cao (high)**: 1080p (Full HD)
- **Trung (medium)**: 720p (HD)
- **Thấp (low)**: 480p (SD)

---

## 🔗 Tham Khảo

- [yt-dlp Documentation](https://github.com/yt-dlp/yt-dlp)
- [yt-dlp Format Selection](https://github.com/yt-dlp/yt-dlp#format-selection)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

---

**💡 Tip:** Chọn "Gốc" để có chất lượng tốt nhất, nhưng file sẽ nặng hơn. Chọn "Trung" hoặc "Thấp" nếu cần tiết kiệm dung lượng hoặc mạng chậm.
