# 🎬 Trình Tải Video - Đa Nền Tảng - MrBem.Shop

## 📖 Giới thiệu

Ứng dụng tải video chuyên nghiệp hỗ trợ 4 nền tảng lớn với **độ phân giải gốc** và **không watermark**.

## ✨ Tính năng

### 🎯 Hỗ trợ 4 nền tảng:
- ✅ **TikTok** - 1920p HD, không logo
- ✅ **Douyin (抖音)** - Chất lượng gốc
- ✅ **Facebook Reels** - Chất lượng gốc  
- ✅ **Instagram Reels** - Chất lượng tốt nhất

### 🎨 Giao diện:
- ✅ Thiết kế chuyên nghiệp với màu xanh dương (Vanta.net style)
- ✅ DPI aware - sắc nét trên màn hình HD/4K
- ✅ Responsive với scrollbar
- ✅ Kích thước tối ưu: 50% chiều rộng, 100% chiều cao màn hình

### ⚙️ Chức năng:
- ✅ Tải video độ phân giải gốc (powered by yt-dlp)
- ✅ Đặt tên file tùy chỉnh
- ✅ Xử lý trùng tên tự động (Lần 2, Lần 3...)
- ✅ Cài đặt cookies cho Douyin & Instagram
- ✅ Nhật ký hoạt động chi tiết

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
python tiktok_downloader_gui.py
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
