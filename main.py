"""
TikTok Content Studio - Main Entry Point
Bộ công cụ hỗ trợ sáng tạo nội dung TikTok
"""
import tkinter as tk
import sys

# Fix DPI scaling trên Windows để chữ và icon KHÔNG BỊ MỜ
if sys.platform == "win32":
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)  # System DPI aware
    except:
        try:
            windll.user32.SetProcessDPIAware()  # Fallback cho Windows 7/8
        except:
            pass

from ui import MainWindow


def main():
    """Entry point của ứng dụng"""
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
