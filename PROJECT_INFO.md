# 📚 Thông Tin Dự Án - TikTok Studio Tool

## 📂 Cấu Trúc Project

```
Tool/
├── main.py                          # ⭐ Entry point chính - Khởi chạy app
├── tiktok_downloader_gui.py         # 🗄️ File cũ (legacy) - Không dùng nữa
├── bin/                             # 🛠️ FFmpeg cho xử lý video
│   └── ffmpeg-master-latest-win64-gpl/
├── config/                          # ⚙️ Cấu hình app
│   └── settings.py                  # Màu sắc, font, kích thước
├── core/                            # 🧠 Logic nghiệp vụ
│   ├── multi_downloader.py          # ⭐ Tải video đa nền tảng (TikTok, IG, FB, YT, Douyin)
│   ├── speech_recognition.py        # 🎤 Nhận diện giọng nói
│   ├── text_to_speech.py            # 🔊 Chuyển text thành giọng
│   ├── trend_scraper.py             # 📈 Lấy xu hướng TikTok
│   ├── idea_generator.py            # 💡 Tạo ý tưởng content
│   ├── content_writer.py            # ✍️ Viết caption & script
│   ├── hashtag_optimizer.py         # #️⃣ Tối ưu hashtag
│   └── video_analyzer.py            # 📊 Phân tích video
├── ui/                              # 🎨 Giao diện người dùng
│   ├── base_window.py               # Cửa sổ chính với sidebar
│   ├── components/                  # Component tái sử dụng
│   │   ├── button.py                # Button với emoji support
│   │   ├── card.py                  # Card container
│   │   └── scrollable.py            # Container có scroll
│   └── pages/                       # 9 trang chức năng
│       ├── home_page.py             # 🏠 Trang chủ
│       ├── downloader_page.py       # ⬇️ Tải video (dùng multi_downloader)
│       ├── speech_page.py           # 🎤 Giọng nói → Text
│       ├── tts_page.py              # 🔊 Text → Giọng nói
│       ├── trend_page.py            # 📈 Nghiên cứu xu hướng
│       ├── idea_page.py             # 💡 Tạo ý tưởng
│       ├── content_page.py          # ✍️ Viết content
│       ├── hashtag_page.py          # #️⃣ Tối ưu hashtag
│       └── analytics_page.py        # 📊 Phân tích video
├── utils/                           # 🔧 Tiện ích
│   ├── clipboard.py                 # Copy/paste
│   └── file_handler.py              # Xử lý file
├── downloads/                       # 📁 Thư mục chứa video đã tải
└── requirements.txt                 # 📦 Dependencies

```

---

## 🎯 Chức Năng Các File Quan Trọng

### 1. **main.py** - Entry Point
```python
# Khởi chạy ứng dụng
# Set DPI awareness cho Windows
# Import BaseWindow và chạy mainloop
```

### 2. **core/multi_downloader.py** - Tải Video Đa Nền Tảng ⭐
**Chức năng:**
- ✅ Phát hiện nền tảng từ URL (TikTok, Instagram, Facebook, Douyin, YouTube Shorts)
- ✅ Tải video chất lượng cao (Best, High, Medium, Low)
- ✅ Hỗ trợ ffmpeg để merge video+audio
- ✅ Callback để cập nhật progress bar
- ✅ Đặt tên file tùy chỉnh với auto-numbering (Lần 2, Lần 3...)
- ✅ Lưu vào thư mục `downloads/`

**Sử dụng:**
```python
downloader = MultiPlatformDownloader()
downloader.download(url, quality='best', callback=None, custom_filename="Video của tôi")
```

### 3. **tiktok_downloader_gui.py** - File Legacy 🗄️
**Trạng thái:** ❌ Không sử dụng nữa (4099 dòng)
**Lý do:** 
- File cũ, monolithic, khó maintain
- Đã được refactor thành kiến trúc modular
- Giữ lại để tham khảo code cũ

**⚠️ KHÔNG CHỈNH SỬA FILE NÀY!**

### 4. **ui/base_window.py** - Main Window
**Chức năng:**
- Header với logo + title + version
- Sidebar menu với 9 mục
- Content area động (load các page)
- Space Blue theme

### 5. **ui/pages/downloader_page.py** - Trang Tải Video
**Chức năng:**
- ✅ Nhập URL với placeholder chìm
- ✅ Đặt tên file tùy chỉnh
- ✅ Chọn chất lượng (Gốc, Cao, Trung, Thấp)
- ✅ Progress bar real-time
- ✅ Nút mở thư mục downloads
- ✅ Log chi tiết

**Dùng:** `core/multi_downloader.py`

---

## 🎨 Theme & Font

### Space Blue Theme
```python
BG_COLOR = "#0A1929"          # Navy blue
CARD_BG = "#1A3A52"           # Lighter blue
ACCENT_COLOR = "#3399FF"      # Bright blue
```

### Font System
```python
FONT_FAMILY = "Segoe UI"      # Text chính
FONT_EMOJI = "Segoe UI Emoji" # Icon/Emoji
```

**Cách dùng:**
```python
# Button với emoji
font=(settings.FONT_EMOJI, 12, "bold")

# Label thường
font=(settings.FONT_FAMILY, 10)
```

---

## 🔧 Dependencies Chính

```
yt-dlp          # Tải video từ nhiều nền tảng
SpeechRecognition  # Nhận diện giọng nói
gTTS            # Text to speech
Pillow          # Xử lý ảnh
```

---

## 🚀 Cách Chạy

```bash
# 1. Activate virtual environment
.\.venv\Scripts\Activate.ps1

# 2. Cài đặt dependencies (lần đầu)
pip install -r requirements.txt

# 3. Chạy app
python main.py
```

---

## 📝 Luồng Tải Video

1. User nhập URL vào `downloader_page.py`
2. `downloader_page.py` gọi `multi_downloader.download()`
3. `multi_downloader.py`:
   - Detect platform từ URL
   - Kiểm tra ffmpeg
   - Dùng yt-dlp để tải
   - Merge video+audio bằng ffmpeg
   - Lưu vào `downloads/` với tên custom
   - Auto-numbering nếu trùng tên
4. Callback progress về UI
5. Hiển thị thông báo hoàn thành

---

## ⚙️ File Tải Xuống

**Format tên:**
- Mặc định: `{platform}_{title}.mp4`
  - Ví dụ: `tiktok_makeup_tutorial.mp4`
- Custom: `{custom_name}.mp4`
  - Ví dụ: `Video của tôi.mp4`
- Trùng tên: `Lần {N} {custom_name}.mp4`
  - Ví dụ: `Lần 2 Video của tôi.mp4`

**Vị trí:** `downloads/` (tự động tạo)

---

## 🎯 Next Steps

### Tối ưu hiển thị emoji:
1. ✅ Dùng `FONT_EMOJI = "Segoe UI Emoji"`
2. ✅ Set font cho Button: `font=(settings.FONT_EMOJI, size, "bold")`
3. ✅ Set font cho Card title: `font=(settings.FONT_EMOJI, size, "bold")`
4. ✅ Menu icons đã dùng Segoe UI Emoji

### Test emoji rendering:
```python
# Trong button.py và card.py
button_font = (self.settings.FONT_EMOJI, self.settings.FONT_SIZE_MEDIUM, "bold")
```

---

## 📞 Support

- FFmpeg location: `bin/ffmpeg-master-latest-win64-gpl/bin/ffmpeg.exe`
- Downloads folder: `downloads/`
- Config: `config/settings.py`

---

**✨ App hoàn chỉnh với 9 chức năng + Space Blue theme + Emoji support!**
