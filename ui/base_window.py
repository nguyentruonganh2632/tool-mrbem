import tkinter as tk
from config.settings import AppSettings
from ui.components import ScrollableContainer
from ui.pages import (
    HomePage, DownloaderPage, SubtitlePage, SpeechPage, TTSPage, TrendPage,
    IdeaPage, ContentPage, HashtagPage, AnalyticsPage
)

class MainWindow:
    """Cửa sổ chính với header + sidebar menu"""

    def __init__(self, root):
        self.root = root
        self.settings = AppSettings()
        self.current_page = None
        self.current_page_id = None
        self.menu_buttons = {}
        self.setup_window()
        self.create_ui()
        # Show home page by default
        self.show_page("home")

    def setup_window(self):
        self.root.title(self.settings.APP_TITLE)
        self.root.geometry(f"{self.settings.WINDOW_WIDTH}x{self.settings.WINDOW_HEIGHT}")
        self.root.configure(bg=self.settings.BG_COLOR)
        self.root.minsize(self.settings.MIN_WIDTH, self.settings.MIN_HEIGHT)

        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def create_ui(self):
        # Header
        header = tk.Frame(
            self.root,
            bg=self.settings.SIDEBAR_BG,
            height=self.settings.HEADER_HEIGHT,
            highlightthickness=1,
            highlightbackground=self.settings.BORDER_COLOR
        )
        header.pack(side=tk.TOP, fill=tk.X)
        header.pack_propagate(False)

        logo_container = tk.Frame(header, bg=self.settings.SIDEBAR_BG)
        logo_container.pack(side=tk.LEFT, padx=25, pady=12)

        tk.Label(
            logo_container,
            text="🎬",
            font=("Segoe UI Emoji", 26),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(side=tk.LEFT, padx=(0, 12))

        title_frame = tk.Frame(logo_container, bg=self.settings.SIDEBAR_BG)
        title_frame.pack(side=tk.LEFT)

        tk.Label(
            title_frame,
            text="MrBem.Shop Tools",
            font=(self.settings.FONT_FAMILY, 15, "bold"),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Tất Cả Trong Một - All in One",
            font=(self.settings.FONT_FAMILY, 9),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(anchor="w")

        tk.Label(
            header,
            text=f"v{self.settings.APP_VERSION}",
            font=(self.settings.FONT_FAMILY, 8, "bold"),
            bg=self.settings.ACCENT_COLOR,
            fg="white",
            padx=8,
            pady=4
        ).pack(side=tk.RIGHT, padx=20)

        # Main container
        main_container = tk.Frame(self.root, bg=self.settings.BG_COLOR)
        main_container.pack(fill=tk.BOTH, expand=True)

        # Sidebar container left
        sidebar_container = tk.Frame(main_container, bg=self.settings.BG_COLOR)
        sidebar_container.pack(side=tk.LEFT, fill=tk.Y)

        self.sidebar = tk.Frame(
            sidebar_container,
            bg=self.settings.SIDEBAR_BG,
            width=self.settings.SIDEBAR_WIDTH,
            highlightthickness=1,
            highlightbackground=self.settings.BORDER_COLOR,
        )
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 1))
        self.sidebar.pack_propagate(False)

        menu_scroll = ScrollableContainer(self.sidebar, settings=self.settings)
        menu_scroll.pack(fill=tk.BOTH, expand=True, pady=0)
        menu_frame = menu_scroll.get_frame()

        self.menu_items = [
            ("🏠", "Trang Chủ", "home"),
            ("📥", "Tải Video", "downloader"),
            ("📝", "Tách Subtitle", "subtitle"),
            ("🎤", "Giọng→Text", "speech"),
            ("🔊", "Text→Giọng", "tts"),
            ("🔥", "Xu Hướng", "trend"),
            ("💡", "Ý Tưởng", "idea"),
            ("✍️", "Viết Content", "content"),
            ("#️⃣", "Hashtag", "hashtag"),
            ("📊", "Phân Tích", "analytics"),
        ]

        for icon, label, page_id in self.menu_items:
            btn = self.create_menu_button(menu_frame, icon, label, page_id)
            self.menu_buttons[page_id] = btn

        # Spacer trước footer
        tk.Frame(menu_frame, bg=self.settings.SIDEBAR_BG, height=50).pack(fill=tk.X)

        footer = tk.Frame(menu_frame, bg=self.settings.SIDEBAR_BG)
        footer.pack(fill=tk.X, pady=(15, 20))

        footer_content = tk.Frame(footer, bg=self.settings.SIDEBAR_BG)
        footer_content.pack(anchor="center")

        tk.Label(
            footer_content,
            text="💙 MrBem.Shop",
            font=(self.settings.FONT_FAMILY, 9, "bold"),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack()

        tk.Label(
            footer_content,
            text="2025 © All rights reserved",
            font=(self.settings.FONT_FAMILY, 7),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(pady=(3, 0))

        # Content area right
        self.content_area = tk.Frame(main_container, bg=self.settings.BG_COLOR)
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(15, 0))

    def create_menu_button(self, parent, icon, label, page_id):
        btn_frame = tk.Frame(
            parent,
            bg=self.settings.SIDEBAR_BG,
            cursor="hand2"
        )
        btn_frame.pack(fill=tk.X, padx=10, pady=3)

        btn = tk.Frame(btn_frame, bg=self.settings.SIDEBAR_BG)
        btn.pack(fill=tk.X, ipady=10, ipadx=12)

        icon_label = tk.Label(
            btn,
            text=icon,
            font=("Segoe UI Emoji", 20),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.FG_COLOR,
            width=2,
            height=1,
            anchor="center"
        )
        icon_label.pack(side=tk.LEFT, padx=(0, 8), pady=0)

        text_label = tk.Label(
            btn,
            text=label,
            font=(self.settings.FONT_FAMILY, 11, "bold"),
            bg=self.settings.SIDEBAR_BG,
            fg=self.settings.FG_COLOR,
            anchor="center",
            pady=0
        )
        text_label.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=0)

        for widget in [btn_frame, btn, icon_label, text_label]:
            widget.bind("<Button-1>", lambda e, p=page_id: self.show_page(p))
            widget.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
            widget.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))

        return btn

    def _on_hover(self, btn, is_enter):
        if is_enter:
            btn.configure(bg=self.settings.SIDEBAR_HOVER)
            for child in btn.winfo_children():
                child.configure(bg=self.settings.SIDEBAR_HOVER)
        else:
            if btn == self.menu_buttons.get(self.current_page_id):
                btn.configure(bg=self.settings.SIDEBAR_ACTIVE)
                for child in btn.winfo_children():
                    child.configure(bg=self.settings.SIDEBAR_ACTIVE)
            else:
                btn.configure(bg=self.settings.SIDEBAR_BG)
                for child in btn.winfo_children():
                    child.configure(bg=self.settings.SIDEBAR_BG)

    def show_page(self, page_id):
        # Clear current page
        for widget in self.content_area.winfo_children():
            widget.destroy()

        # Update button states
        for pid, btn in self.menu_buttons.items():
            if pid == page_id:
                btn.configure(bg=self.settings.SIDEBAR_ACTIVE)
                for child in btn.winfo_children():
                    child.configure(bg=self.settings.SIDEBAR_ACTIVE)
            else:
                btn.configure(bg=self.settings.SIDEBAR_BG)
                for child in btn.winfo_children():
                    child.configure(bg=self.settings.SIDEBAR_BG)

        self.current_page_id = page_id

        # Create new page
        page_map = {
            "home": HomePage,
            "downloader": DownloaderPage,
            "subtitle": SubtitlePage,
            "speech": SpeechPage,
            "tts": TTSPage,
            "trend": TrendPage,
            "idea": IdeaPage,
            "content": ContentPage,
            "hashtag": HashtagPage,
            "analytics": AnalyticsPage,
        }

        PageClass = page_map.get(page_id)
        if PageClass:
            self.current_page = PageClass(self.content_area, self.settings)
            
            # Pack if it's a Frame-based page
            if hasattr(self.current_page, 'pack'):
                self.current_page.pack(fill=tk.BOTH, expand=True)
