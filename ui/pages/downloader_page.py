"""
Trang Tải Video Đa Nền Tảng
Hỗ trợ: TikTok, Instagram, Facebook, Dou        # URL input
        url_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        url_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            url_frame,
            text="Đường dẫn:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))e Shorts
"""
import tkinter as tk
from tkinter import messagebox, ttk
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.multi_downloader import MultiPlatformDownloader


class DownloaderPage:
    """Trang tải video đa nền tảng"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.downloader = MultiPlatformDownloader()
        self.create_ui()
    
    def create_ui(self):
        """Tạo giao diện với scroll"""
        # SCROLLABLE container cho toàn bộ nội dung
        scroll_container = ScrollableContainer(self.parent, settings=self.settings)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        container = scroll_container.get_frame()
        container.configure(bg=self.settings.BG_COLOR)
        
        # Padding frame
        content = tk.Frame(container, bg=self.settings.BG_COLOR)
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Header
        header_card = Card(content, title="📥 Tải Video Đa Nền Tảng", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc_frame = tk.Frame(header_card, bg=self.settings.CARD_BG)
        desc_frame.pack(padx=20, pady=(0, 15))
        
        tk.Label(
            desc_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack()
        
        # Platform badges
        badges_frame = tk.Frame(desc_frame, bg=self.settings.CARD_BG)
        badges_frame.pack(pady=(5, 0))
        
        platforms = [
            ("🎵 TikTok", "#FE2C55"),
            ("📸 Instagram", "#E4405F"),
            ("👥 Facebook", "#1877F2"),
            ("🎵 Douyin", "#000000"),
            ("▶️ YouTube", "#FF0000")
        ]
        
        for platform_name, color in platforms:
            badge = tk.Label(
                badges_frame,
                text=platform_name,
                font=(self.settings.FONT_EMOJI, 8, "bold"),
                bg=color,
                fg="white",
                padx=8,
                pady=3
            )
            badge.pack(side=tk.LEFT, padx=3)
        
        # Input card
        input_card = Card(content, title="🔗 Nhập Liên Kết", settings=self.settings)
        input_card.pack(fill=tk.X, pady=(0, 10))
        
        # URL input
        url_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        url_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            url_frame,
            text="Đường Dẫn:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.url_entry = tk.Entry(
            url_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            relief=tk.SOLID,
            bd=2
        )
        self.url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=5)
        
        # Placeholder cho URL entry
        self.url_placeholder = " Dán link video từ TikTok, Instagram, Facebook..."
        self.url_entry.insert(0, self.url_placeholder)
        self.url_entry.config(fg=self.settings.TEXT_MUTED)
        
        def url_focus_in(event):
            if self.url_entry.get() == self.url_placeholder:
                self.url_entry.delete(0, tk.END)
                self.url_entry.config(fg=self.settings.FG_COLOR)
        
        def url_focus_out(event):
            if not self.url_entry.get().strip():
                self.url_entry.insert(0, self.url_placeholder)
                self.url_entry.config(fg=self.settings.TEXT_MUTED)
        
        self.url_entry.bind("<FocusIn>", url_focus_in)
        self.url_entry.bind("<FocusOut>", url_focus_out)
        
        RoundedButton(
            url_frame,
            text="📋 Dán",
            command=self.paste_url,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        # Filename input
        filename_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        filename_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        tk.Label(
            filename_frame,
            text="Tên file:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.filename_entry = tk.Entry(
            filename_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            relief=tk.SOLID,
            bd=2
        )
        self.filename_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=5)
        
        # Placeholder cho filename
        self.filename_placeholder = " Để Trống Để Sử Dụng Tên Mặc Định"
        self.filename_entry.insert(0, self.filename_placeholder)
        self.filename_entry.config(fg=self.settings.TEXT_MUTED)
        
        def filename_focus_in(event):
            if self.filename_entry.get() == self.filename_placeholder:
                self.filename_entry.delete(0, tk.END)
                self.filename_entry.config(fg=self.settings.FG_COLOR)
        
        def filename_focus_out(event):
            if not self.filename_entry.get().strip():
                self.filename_entry.insert(0, self.filename_placeholder)
                self.filename_entry.config(fg=self.settings.TEXT_MUTED)
        
        self.filename_entry.bind("<FocusIn>", filename_focus_in)
        self.filename_entry.bind("<FocusOut>", filename_focus_out)


        
        
        # Quality selection
        quality_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        quality_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        tk.Label(
            quality_frame,
            text="Chất lượng:           ",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 15))
        
        self.quality_var = tk.StringVar(value="best")
        qualities = [
            ("🔥 Gốc", "best"),
            ("⭐ Cao", "high"),
            ("💚 Trung", "medium"),
            ("💙 Thấp", "low")
        ]
        
        for label, value in qualities:
            tk.Radiobutton(
                quality_frame,
                text=label,
                variable=self.quality_var,
                value=value,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.BG_COLOR,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR
            ).pack(side=tk.LEFT, padx=8)
        
        # Buttons
        btn_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        btn_frame.pack(pady=(0, 15))
        
        # RoundedButton(
        #     btn_frame,
        #     text="ℹ️ Xem Thông Tin",
        #     command=self.get_info,
        #     settings=self.settings
        # ).pack(side=tk.LEFT, padx=5)
        
        RoundedButton(
            btn_frame,
            text="⬇️ Tải Xuống",
            command=self.download_video,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        RoundedButton(
            btn_frame,
            text="📁 Mở Thư Mục",
            command=self.open_download_folder,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        # RoundedButton(
        #     btn_frame,
        #     text="🗑️ Xóa",
        #     command=self.clear_input,
        #     bg=self.settings.ERROR_COLOR,
        #     settings=self.settings
        # ).pack(side=tk.LEFT, padx=5)
        
        # Status
        status_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        status_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        self.status_label = tk.Label(
            status_frame,
            text="⏸ Sẵn Sàng Để tải xuống!",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.status_label.pack(fill=tk.X)
        
        # Progress bar
        self.progress = ttk.Progressbar(status_frame, mode='indeterminate', length=300)
        
        # Info card
        info_card = Card(content, title="📋 Thông Tin & Nhật Ký", settings=self.settings)
        info_card.pack(fill=tk.BOTH, expand=True)
        
        self.info_text = ScrollableText(info_card, height=12, settings=self.settings)
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
        
        # Welcome
        self.info_text.insert("1.0", """═══════════════════════════════════════════
║   TRÌNH TẢI VIDEO ĐA NỀN TẢNG - MrBem   ║
═══════════════════════════════════════════

✨ Hỗ trợ: TikTok, Instagram, Facebook, Douyin, YouTube

📖 Hướng dẫn:
1. Dán link video
2. Chọn chất lượng (Gốc = tốt nhất)
3. Click Tải Xuống

💾 Video lưu tại thư mục: Video đã tải xuống
═══════════════════════════════════════════
""")
    
    def paste_url(self):
        """Dán URL"""
        try:
            url = self.parent.clipboard_get()
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, url)
            self.url_entry.config(fg=self.settings.FG_COLOR)  # Đổi màu khi paste
            platform = self.downloader.detect_platform(url)
            if platform != 'unknown':
                self.status_label.config(text=f"✅ {platform.upper()}", fg=self.settings.SUCCESS_COLOR)
        except:
            messagebox.showwarning("Cảnh báo", "Clipboard Trống!")
    
    def open_download_folder(self):
        """Mở Thư mục downloads"""
        import os
        import subprocess
        from pathlib import Path
        
        download_folder = Path("downloads")
        download_folder.mkdir(exist_ok=True)  # Tạo nếu chưa có
        
        # Mở thư mục bằng explorer trên Windows
        try:
            subprocess.Popen(f'explorer "{download_folder.absolute()}"')
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không Thể Mở Thư Mục: {str(e)}")
    
    def clear_input(self):
        """Xóa"""
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, self.url_placeholder)
        self.url_entry.config(fg=self.settings.TEXT_MUTED)
        self.status_label.config(text="⏸️ Sẵn Sàng", fg=self.settings.TEXT_MUTED)
    
    def get_info(self):
        """Lấy thông tin"""
        url = self.url_entry.get().strip()
        if not url or url == self.url_placeholder:
            messagebox.showwarning("Cảnh Báo", "Vui Lòng Nhập Đường Dẫn Video!")
            return
        if not self.downloader.is_valid_url(url):
            messagebox.showerror("Lỗi", "Đường Dẫn Không Hợp Lệ Hoặc Nền Tảng Không Được Hỗ Trợ!")
            return

        self.status_label.config(text="⏳ Đang Lấy Thông Tin...", fg=self.settings.WARNING_COLOR)
        self.progress.pack(fill=tk.X, pady=(5, 0))
        self.progress.start()
        
        def get():
            result = self.downloader.get_video_info(url)
            self.progress.stop()
            self.progress.pack_forget()
            if result["success"]:
                d = result["data"]
                self.info_text.insert(tk.END, f"\n📹 {d['platform']}: {d['title']}\n👤 {d['author']}\n⏱️ {d['duration']}s | 👀 {d['views']:,}\n\n")
                self.info_text.see(tk.END)
                self.status_label.config(text="✅ OK", fg=self.settings.SUCCESS_COLOR)
            else:
                messagebox.showerror("Lỗi", result["error"])
        
        import threading
        threading.Thread(target=get, daemon=True).start()
    
    def download_video(self):
        """Tải video"""
        url = self.url_entry.get().strip()
        if not url or url == self.url_placeholder or not self.downloader.is_valid_url(url):
            messagebox.showwarning("Cảnh Báo", "Đường Dẫn Không Hợp Lệ!")
            return
        
        # Lấy tên file tùy chỉnh (nếu có)
        custom_filename = self.filename_entry.get().strip()
        if custom_filename == self.filename_placeholder:
            custom_filename = None
        
        platform = self.downloader.detect_platform(url)
        self.status_label.config(text=f"⬇️ Đang Tải {platform.upper()}...", fg=self.settings.WARNING_COLOR)
        self.progress.pack(fill=tk.X, pady=(5, 0))
        self.progress.start()
        self.info_text.insert(tk.END, f"\n⬇️ Tải: {url}\n")
        
        def callback(result):
            if result.get("progress"):
                d = result["data"]
                self.status_label.config(text=f"⬇️ {d['percent']} - {d['speed']}")
            elif result["success"]:
                self.progress.stop()
                self.progress.pack_forget()
                d = result["data"]
                self.info_text.insert(tk.END, f"✅ {d['platform']}: {d['filename']} ({d['size']})\n\n")
                self.info_text.see(tk.END)
                self.status_label.config(text="✅ Hoàn Thành!", fg=self.settings.SUCCESS_COLOR)
                messagebox.showinfo("Thành Công", f"✅ Đã Tải Xong!\n\n📁 {d['filename']}")
            else:
                self.progress.stop()
                self.progress.pack_forget()
                self.status_label.config(text="❌ Lỗi", fg=self.settings.ERROR_COLOR)
                self.info_text.insert(tk.END, f"❌ {result['error']}\n\n")
                self.info_text.see(tk.END)
                messagebox.showerror("Lỗi", result["error"])
        
        self.downloader.download(url, quality=self.quality_var.get(), callback=callback, custom_filename=custom_filename)
