"""
Button Component - Space Blue Theme với hiệu ứng đẹp
"""
import tkinter as tk


class RoundedButton(tk.Button):
    """Button với style Space Blue và hover effect"""
    
    def __init__(self, parent, text="", command=None, bg=None, settings=None, **kwargs):
        from config.settings import AppSettings
        self.settings = settings or AppSettings()
        self.default_bg = bg or self.settings.ACCENT_COLOR
        self.hover_bg = self._darken_color(self.default_bg)
        
        # Tạo font tuple hỗ trợ emoji
        button_font = (self.settings.FONT_EMOJI, self.settings.FONT_SIZE_MEDIUM, "bold")
        
        super().__init__(
            parent,
            text=text,
            command=command,
            font=button_font,
            bg=self.default_bg,
            fg="white",
            activebackground=self.hover_bg,
            activeforeground="white",
            relief=tk.SOLID,  # Thay FLAT thành SOLID
            bd=2,  # Thêm viền
            borderwidth=2,
            highlightthickness=1,
            highlightbackground=self.settings.BORDER_COLOR,
            padx=24,  # Tăng padding
            pady=12,
            cursor="hand2",
            **kwargs
        )
        
        # Hover effects
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
    
    def _on_enter(self, e):
        """Hover vào"""
        self['background'] = self.hover_bg
    
    def _on_leave(self, e):
        """Hover ra"""
        self['background'] = self.default_bg
    
    def _darken_color(self, hex_color):
        """Làm tối màu để tạo hover effect"""
        try:
            # Remove # if present
            hex_color = hex_color.lstrip('#')
            
            # Convert to RGB
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
            
            # Darken by 20%
            r = max(0, int(r * 0.8))
            g = max(0, int(g * 0.8))
            b = max(0, int(b * 0.8))
            
            # Convert back to hex
            return f'#{r:02x}{g:02x}{b:02x}'
        except:
            return "#1565C0"  # Fallback
