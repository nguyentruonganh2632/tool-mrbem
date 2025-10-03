"""
Card Component - Space Blue Theme với border rõ ràng
"""
import tkinter as tk


class Card(tk.Frame):
    """Card widget với border nét và shadow effect - Cân đối"""
    
    def __init__(self, parent, title="", settings=None, **kwargs):
        from config.settings import AppSettings
        self.settings = settings or AppSettings()
        
        super().__init__(
            parent,
            bg=self.settings.CARD_BG,
            relief=tk.SOLID,
            bd=2,
            highlightthickness=1,
            highlightbackground=self.settings.BORDER_COLOR,
            highlightcolor=self.settings.ACCENT_COLOR,
            **kwargs
        )
        
        if title:
            title_frame = tk.Frame(self, bg=self.settings.CARD_BG)
            title_frame.pack(fill=tk.X, padx=20, pady=(15, 8))
            
            # Font hỗ trợ emoji
            title_font = (self.settings.FONT_EMOJI, self.settings.FONT_SIZE_LARGE, "bold")
            
            tk.Label(
                title_frame,
                text=title,
                font=title_font,
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(side=tk.LEFT)
            
            # Accent line
            tk.Frame(
                self,
                bg=self.settings.ACCENT_COLOR,
                height=3
            ).pack(fill=tk.X, padx=20, pady=(0, 10))
    
    def add_section(self, title):
        """Thêm section với tiêu đề"""
        section_font = (self.settings.FONT_EMOJI, self.settings.FONT_SIZE_MEDIUM, "bold")
        section_label = tk.Label(
            self,
            text=title,
            font=section_font,
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        section_label.pack(anchor=tk.W, padx=20, pady=(15, 5))
        return section_label
