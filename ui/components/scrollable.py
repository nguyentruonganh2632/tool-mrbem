"""
Scrollable Components với hỗ trợ cuộn tốt hơn - Space Blue Theme
"""
import tkinter as tk
from tkinter import scrolledtext


class ScrollableContainer(tk.Frame):
    """Container có thanh cuộn với mousewheel support tốt"""
    
    def __init__(self, parent, settings=None, **kwargs):
        from config.settings import AppSettings
        self.settings = settings or AppSettings()
        
        super().__init__(parent, bg=self.settings.BG_COLOR, **kwargs)
        
        # Canvas với scrollbar style đẹp
        self.canvas = tk.Canvas(
            self,
            bg=self.settings.BG_COLOR,
            highlightthickness=0,
            bd=0
        )
        
        # Scrollbar với custom style
        self.scrollbar = tk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview,
            width=14,
            bg=self.settings.CARD_BG,
            troughcolor=self.settings.BG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            bd=0,
            relief=tk.FLAT
        )
        
        self.scrollable_frame = tk.Frame(
            self.canvas,
            bg=self.settings.BG_COLOR
        )
        
        # Bind configure
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Pack
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Enhanced mouse wheel support
        self._bind_mousewheel(self.canvas)
        self._bind_mousewheel(self.scrollable_frame)
        
        # Bind để cập nhật children khi map
        self.scrollable_frame.bind("<Map>", lambda e: self._bind_to_all_children(self.scrollable_frame))
        
        # Smooth scrolling
        self.scroll_speed = 3
    
    def _bind_mousewheel(self, widget):
        """Bind mousewheel cho widget"""
        # Windows/Mac
        widget.bind("<MouseWheel>", self._on_mousewheel)
        # Linux
        widget.bind("<Button-4>", self._on_mousewheel)
        widget.bind("<Button-5>", self._on_mousewheel)
    
    def _bind_to_all_children(self, widget):
        """Bind mousewheel cho tất cả children"""
        for child in widget.winfo_children():
            self._bind_mousewheel(child)
            if child.winfo_children():
                self._bind_to_all_children(child)
    
    def _on_mousewheel(self, event):
        """Xử lý cuộn chuột với tốc độ tùy chỉnh"""
        if event.num == 5 or event.delta < 0:
            # Scroll down
            self.canvas.yview_scroll(self.scroll_speed, "units")
        elif event.num == 4 or event.delta > 0:
            # Scroll up
            self.canvas.yview_scroll(-self.scroll_speed, "units")
        return "break"
    
    def get_frame(self):
        """Lấy frame để pack widgets vào"""
        return self.scrollable_frame


class ScrollableText(scrolledtext.ScrolledText):
    """ScrolledText với style Space Blue và cuộn mượt"""
    
    def __init__(self, parent, height=10, settings=None, **kwargs):
        from config.settings import AppSettings
        self.settings = settings or AppSettings()
        
        super().__init__(
            parent,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            selectbackground=self.settings.ACCENT_COLOR,
            selectforeground="white",
            height=height,
            relief=tk.SOLID,
            borderwidth=2,
            bd=2,
            highlightthickness=0,
            wrap=tk.WORD,
            **kwargs
        )
        
        # Smooth scrolling
        self.scroll_speed = 2
        self.bind("<MouseWheel>", self._on_mousewheel)
        self.bind("<Button-4>", self._on_mousewheel)
        self.bind("<Button-5>", self._on_mousewheel)
        
        # Style scrollbar
        try:
            self.vbar.config(
                width=14,
                bg=self.settings.CARD_BG,
                troughcolor=self.settings.BG_COLOR,
                activebackground=self.settings.ACCENT_COLOR,
                bd=0,
                relief=tk.FLAT
            )
        except:
            pass
    
    def _on_mousewheel(self, event):
        """Cuộn mượt hơn"""
        if event.num == 5 or event.delta < 0:
            self.yview_scroll(self.scroll_speed, "units")
        elif event.num == 4 or event.delta > 0:
            self.yview_scroll(-self.scroll_speed, "units")
        return "break"
