# 🎬 TikTok Content Studio - Professional Analytics & Downloader

## 📖 Giới thiệu

Bộ công cụ TikTok chuyên nghiệp với analytics engine và multi-platform downloader. Tích hợp tính năng phân tích video theo chuẩn VidIQ/Social Blade và tải video chất lượng cao từ 4 nền tảng lớn.

## ✨ Tính năng chính

### 📊 **Professional Analytics Engine**
- ✅ **Performance Scoring** - VidIQ/TubeBuddy style analysis
- ✅ **SEO Analysis** - Title, hashtag optimization
- ✅ **Engagement Metrics** - Advanced ratios & quality assessment
- ✅ **Competitor Analysis** - Social Blade style benchmarking
- ✅ **Growth Prediction** - AI-powered growth potential
- ✅ **Real-time Dashboard** - Professional UI with charts

### 🎯 **Multi-Platform Downloader**
- ✅ **TikTok** - 1920p HD, không logo
- ✅ **Douyin (抖音)** - Chất lượng gốc
- ✅ **Facebook Reels** - Chất lượng gốc  
- ✅ **Instagram Reels** - Chất lượng tốt nhất
- ✅ **Batch Download** - Tải nhiều video cùng lúc

### 🎨 **Professional Interface**
- ✅ **9-Page Navigation** - Complete content studio
- ✅ **Space Blue Theme** - Modern professional design
- ✅ **DPI Aware** - Sắc nét trên màn hình HD/4K
- ✅ **Scrollable Layout** - Responsive design
- ✅ **Component System** - Cards, buttons, forms

### 🛠️ **Content Creation Tools**
- ✅ **Video Analytics** - Comprehensive performance analysis
- ✅ **Hashtag Optimizer** - SEO & trending analysis
- ✅ **Idea Generator** - Content inspiration
- ✅ **Trend Scraper** - Market research tools
- ✅ **TTS & Speech Recognition** - Voice features

## 🚀 Hướng dẫn sử dụng

### Cách 1: Chạy file .exe (Khuyến nghị)
1. Mở thư mục `dist`
2. Double-click file `Video_Downloader_MrBem.exe`
3. Chọn nền tảng, dán link video và nhấn "Tải Video"

### Cách 2: Chạy từ source code
```bash
# Cài đặt thư viện
pip install -r requirements.txt

# Chạy ứng dụng
python main.py
```

## 🍪 Cài đặt Cookies (cho Douyin & Instagram)

1. Nhấn nút **"⚙️ Cài đặt Cookies"** ở góc phải trên
2. Làm theo hướng dẫn trong cửa sổ để lấy cookies
3. Dán cookies vào và nhấn **"💾 Lưu"**

Chi tiết xem file: [COOKIES_GUIDE.md](COOKIES_GUIDE.md)

## 📦 Build lại file .exe

```bash
# Chạy file build
.\build_gui.bat

# File .exe sẽ được tạo trong thư mục dist
```

## 🛠️ Công nghệ sử dụng

- **Python 3.13+**
- **Tkinter** - Giao diện GUI
- **yt-dlp** - Download engine
- **PyInstaller** - Đóng gói thành .exe

## 📋 Yêu cầu hệ thống

- Windows 10/11
- Kết nối Internet
- Màn hình tối thiểu: 1280x720

## 📁 Cấu trúc dự án

```
tool/
├── dist/
│   ├── Video_Downloader_MrBem.exe  # File thực thi
│   ├── downloads/                   # Thư mục lưu video
│   └── cookies.json                 # File cookies
├── tiktok_downloader_gui.py         # Source code chính
├── build_gui.bat                    # Script build
├── requirements.txt                 # Danh sách thư viện
├── cookies.json                     # File cookies (root)
├── COOKIES_GUIDE.md                 # Hướng dẫn cookies
└── README.md                        # File này

```

## ⚠️ Lưu ý

- Video sẽ được lưu vào thư mục `downloads`
- TikTok không cần cookies
- Douyin & Instagram cần cookies để tải video private
- Facebook Reels không cần cookies

## 🎨 Bảng màu

### Màu xanh dương (Vanta.net style):
- `#3B82F6` (blue-500) - Accent color
- `#2563EB` (blue-600) - Primary button

### Màu nền & chữ:
- `#F9FAFB` (gray-50) - Chữ sáng
- `#111827` (gray-900) - Nền tối chính
- `#1F2937` (gray-800) - Nền card

## 📞 Liên hệ

**MrBem.Shop**  
Design by MrBem.Shop

---

© 2025 MrBem.Shop - All rights reserved
