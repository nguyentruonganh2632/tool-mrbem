"""
Build script cho MrBem.Shop Tools
Tạo file exe bằng PyInstaller
"""
import PyInstaller.__main__
import os

# Lấy đường dẫn thư mục hiện tại
current_dir = os.path.dirname(os.path.abspath(__file__))

# Cấu hình PyInstaller
PyInstaller.__main__.run([
    'main.py',                          # File chính
    '--name=MrBemShop_Tools',           # Tên file exe
    '--onefile',                        # Build thành 1 file exe duy nhất
    '--windowed',                       # Không hiện console
    '--clean',                          # Xóa cache trước khi build
    f'--distpath={os.path.join(current_dir, "dist")}',  # Thư mục output
    f'--workpath={os.path.join(current_dir, "build")}', # Thư mục build temp
    '--add-data=config;config',         # Thêm folder config
    '--add-data=core;core',             # Thêm folder core
    '--add-data=ui;ui',                 # Thêm folder ui
    '--add-data=utils;utils',           # Thêm folder utils
    '--add-data=bin;bin',               # Thêm folder bin (ffmpeg)
    '--hidden-import=tkinter',
    '--hidden-import=yt_dlp',
    '--hidden-import=requests',
    '--hidden-import=Pillow',
    '--hidden-import=gtts',
    '--hidden-import=pyttsx3',
    '--hidden-import=SpeechRecognition',
    '--collect-all=yt_dlp',
    '--collect-all=gtts',
    '--collect-all=pyttsx3',
    '--noconfirm',                      # Không hỏi confirm
])

print("\n✅ Build hoàn tất!")
print(f"📁 File exe: {os.path.join(current_dir, 'dist', 'MrBemShop_Tools.exe')}")
