"""
Enhanced UI Components cho Modern Design System
Base components được tái sử dụng cho tất cả các page
"""
import tkinter as tk
from tkinter import ttk


class ModernCard:
    """Card component với header và content đẹp mắt"""
    
    def __init__(self, parent, title="", header_color=None, settings=None):
        self.settings = settings or {}
        self.parent = parent
        
        # Main card frame
        self.card_frame = tk.Frame(parent, bg=getattr(settings, 'CARD_BG', '#ffffff'), relief=tk.SOLID, bd=1)
        
        # Header với color tuỳ chỉnh
        if header_color is None:
            header_color = getattr(settings, 'ACCENT_COLOR', '#5cb85c')
            
        self.header_frame = tk.Frame(self.card_frame, bg=header_color, height=40)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)
        
        if title:
            tk.Label(
                self.header_frame,
                text=title,
                font=(getattr(settings, 'FONT_EMOJI', 'Segoe UI Emoji'), 12, "bold"),
                bg=header_color,
                fg="white"
            ).pack(side=tk.LEFT, padx=15, pady=8)
        
        # Content area
        self.content_frame = tk.Frame(self.card_frame, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
    
    def pack(self, **kwargs):
        """Pack the card"""
        self.card_frame.pack(**kwargs)
    
    def grid(self, **kwargs):
        """Grid the card"""
        self.card_frame.grid(**kwargs)
    
    def get_content_frame(self):
        """Get content frame để add widgets"""
        return self.content_frame
    
    def add_status_label(self, text=""):
        """Thêm status label vào header"""
        self.status_label = tk.Label(
            self.header_frame,
            text=text,
            font=(getattr(self.settings, 'FONT_FAMILY', 'Segoe UI'), 10),
            bg=self.header_frame.cget('bg'),
            fg="white"
        )
        self.status_label.pack(side=tk.RIGHT, padx=15, pady=8)
        return self.status_label


class ModernButton:
    """Enhanced button với nhiều style options"""
    
    def __init__(self, parent, text="", command=None, style="primary", size="medium", settings=None):
        self.settings = settings or {}
        
        # Define styles
        styles = {
            "primary": {
                "bg": getattr(settings, 'ACCENT_COLOR', '#5cb85c'),
                "fg": "white",
                "active_bg": "#4a7c59"
            },
            "secondary": {
                "bg": getattr(settings, 'BUTTON_COLOR', '#007bff'),
                "fg": "white", 
                "active_bg": "#0056b3"
            },
            "success": {
                "bg": getattr(settings, 'SUCCESS_COLOR', '#28a745'),
                "fg": "white",
                "active_bg": "#1e7e34"
            },
            "warning": {
                "bg": getattr(settings, 'WARNING_COLOR', '#ffc107'),
                "fg": "white",
                "active_bg": "#e0a800"
            },
            "danger": {
                "bg": "#dc3545",
                "fg": "white",
                "active_bg": "#c82333"
            }
        }
        
        # Define sizes
        sizes = {
            "small": {"font_size": 9, "padx": 12, "pady": 6},
            "medium": {"font_size": 11, "padx": 15, "pady": 10},
            "large": {"font_size": 14, "padx": 40, "pady": 15}
        }
        
        current_style = styles.get(style, styles["primary"])
        current_size = sizes.get(size, sizes["medium"])
        
        self.button = tk.Button(
            parent,
            text=text,
            command=command,
            font=(getattr(settings, 'FONT_EMOJI', 'Segoe UI Emoji'), current_size["font_size"], "bold"),
            bg=current_style["bg"],
            fg=current_style["fg"],
            activebackground=current_style["active_bg"],
            relief=tk.FLAT,
            bd=0,
            padx=current_size["padx"],
            pady=current_size["pady"],
            cursor="hand2"
        )
    
    def pack(self, **kwargs):
        self.button.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.button.grid(**kwargs)
    
    def config(self, **kwargs):
        self.button.config(**kwargs)


class ModernInputGroup:
    """Input group với label và styling đẹp"""
    
    def __init__(self, parent, label="", placeholder="", settings=None):
        self.settings = settings or {}
        self.parent = parent
        self.placeholder = placeholder
        
        # Group frame
        self.group_frame = tk.LabelFrame(
            parent,
            text=label,
            font=(getattr(settings, 'FONT_EMOJI', 'Segoe UI Emoji'), 10, "bold"),
            bg=getattr(settings, 'CARD_BG', '#ffffff'),
            fg=getattr(settings, 'FG_COLOR', '#000000'),
            bd=1,
            relief=tk.SOLID
        )
        
        # Input frame
        self.input_frame = tk.Frame(self.group_frame, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        self.input_frame.pack(fill=tk.X, padx=12, pady=8)
        
        # Entry widget
        self.entry = tk.Entry(
            self.input_frame,
            font=(getattr(settings, 'FONT_FAMILY', 'Segoe UI'), 11),
            bg=getattr(settings, 'BG_COLOR', '#f8f9fa'),
            fg=getattr(settings, 'FG_COLOR', '#000000'),
            insertbackground=getattr(settings, 'ACCENT_COLOR', '#5cb85c'),
            relief=tk.SOLID,
            bd=1
        )
        
        # Setup placeholder
        if placeholder:
            self.setup_placeholder()
    
    def pack(self, **kwargs):
        self.group_frame.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.group_frame.grid(**kwargs)
    
    def get_entry(self):
        return self.entry
    
    def get_frame(self):
        return self.input_frame
    
    def setup_placeholder(self):
        """Setup placeholder behavior"""
        self.entry.insert(0, self.placeholder)
        self.entry.config(fg=getattr(self.settings, 'TEXT_MUTED', '#6c757d'))
        
        def focus_in(event):
            if self.entry.get() == self.placeholder:
                self.entry.delete(0, tk.END)
                self.entry.config(fg=getattr(self.settings, 'FG_COLOR', '#000000'))
        
        def focus_out(event):
            if not self.entry.get().strip():
                self.entry.insert(0, self.placeholder)
                self.entry.config(fg=getattr(self.settings, 'TEXT_MUTED', '#6c757d'))
        
        self.entry.bind("<FocusIn>", focus_in)
        self.entry.bind("<FocusOut>", focus_out)
    
    def get_value(self):
        """Get value (excluding placeholder)"""
        value = self.entry.get()
        return "" if value == self.placeholder else value


class TwoColumnLayout:
    """2-column responsive layout"""
    
    def __init__(self, parent, settings=None):
        self.settings = settings or {}
        
        # Main container
        self.container = tk.Frame(parent, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        
        # Left column
        self.left_column = tk.Frame(self.container, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        self.left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Right column
        self.right_column = tk.Frame(self.container, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        self.right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
    
    def pack(self, **kwargs):
        self.container.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.container.grid(**kwargs)
    
    def get_left_column(self):
        return self.left_column
    
    def get_right_column(self):
        return self.right_column


class ButtonGrid:
    """Grid layout cho buttons với responsive design"""
    
    def __init__(self, parent, columns=3, settings=None):
        self.settings = settings or {}
        self.columns = columns
        
        # Container
        self.container = tk.Frame(parent, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        
        # Configure grid weights
        for i in range(columns):
            self.container.grid_columnconfigure(i, weight=1)
        
        self.current_row = 0
        self.current_col = 0
    
    def pack(self, **kwargs):
        self.container.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.container.grid(**kwargs)
    
    def add_button(self, text="", command=None, style="secondary", **kwargs):
        """Add button to grid"""
        button = ModernButton(
            self.container,
            text=text,
            command=command,
            style=style,
            settings=self.settings
        )
        
        # Calculate padding based on position
        padx_left = 0 if self.current_col == 0 else 4
        padx_right = 0 if self.current_col == self.columns - 1 else 4
        padx = (padx_left, padx_right)
        
        button.grid(
            row=self.current_row,
            column=self.current_col,
            padx=padx,
            sticky="ew",
            **kwargs
        )
        
        # Move to next position
        self.current_col += 1
        if self.current_col >= self.columns:
            self.current_col = 0
            self.current_row += 1
        
        return button


class ModernRadioGroup:
    """Radio button group với modern styling"""
    
    def __init__(self, parent, title="", options=[], variable=None, settings=None, orientation="horizontal"):
        self.settings = settings or {}
        self.variable = variable or tk.StringVar()
        
        # Group frame
        self.group_frame = tk.LabelFrame(
            parent,
            text=title,
            font=(getattr(settings, 'FONT_EMOJI', 'Segoe UI Emoji'), 10, "bold"),
            bg=getattr(settings, 'CARD_BG', '#ffffff'),
            fg=getattr(settings, 'FG_COLOR', '#000000'),
            bd=1,
            relief=tk.SOLID
        )
        
        # Radio frame
        self.radio_frame = tk.Frame(self.group_frame, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        self.radio_frame.pack(fill=tk.X, padx=12, pady=8)
        
        # Create radio buttons
        self.radios = []
        for i, (text, value) in enumerate(options):
            if orientation == "vertical":
                option_frame = tk.Frame(self.radio_frame, bg=getattr(settings, 'CARD_BG', '#ffffff'))
                option_frame.pack(fill=tk.X, pady=2)
            else:
                option_frame = tk.Frame(self.radio_frame, bg=getattr(settings, 'CARD_BG', '#ffffff'))
                option_frame.pack(side=tk.LEFT, padx=(0, 15))
            
            rb = tk.Radiobutton(
                option_frame,
                text=text,
                variable=self.variable,
                value=value,
                font=(getattr(settings, 'FONT_EMOJI', 'Segoe UI Emoji'), 10),
                bg=getattr(settings, 'CARD_BG', '#ffffff'),
                fg=getattr(settings, 'FG_COLOR', '#000000'),
                activebackground=getattr(settings, 'CARD_BG', '#ffffff'),
                selectcolor=getattr(settings, 'ACCENT_COLOR', '#5cb85c'),
                bd=0,
                cursor="hand2"
            )
            rb.pack()
            self.radios.append(rb)
    
    def pack(self, **kwargs):
        self.group_frame.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.group_frame.grid(**kwargs)
    
    def get_variable(self):
        return self.variable


class EnhancedScrollableFrame:
    """Scrollable frame với canvas như TTS page"""
    
    def __init__(self, parent, settings=None):
        self.settings = settings or {}
        self.parent = parent
        
        # Main container
        self.main_container = tk.Frame(parent, bg=getattr(settings, 'BG_COLOR', '#f8f9fa'))
        
        # Canvas và scrollbar
        self.canvas = tk.Canvas(
            self.main_container,
            bg=getattr(settings, 'BG_COLOR', '#f8f9fa'),
            highlightthickness=0,
            bd=0
        )
        
        self.scrollbar = tk.Scrollbar(
            self.main_container,
            orient="vertical",
            command=self.canvas.yview,
            width=16,
            bg=getattr(settings, 'CARD_BG', '#ffffff'),
            troughcolor=getattr(settings, 'BG_COLOR', '#f8f9fa'),
            activebackground=getattr(settings, 'ACCENT_COLOR', '#5cb85c'),
            bd=0
        )
        
        # Scrollable frame
        self.scrollable_frame = tk.Frame(self.canvas, bg=getattr(settings, 'BG_COLOR', '#f8f9fa'))
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Pack canvas and scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Bind events
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        self.bind_mousewheel()
    
    def pack(self, **kwargs):
        self.main_container.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.main_container.grid(**kwargs)
    
    def get_frame(self):
        """Get the scrollable frame"""
        return self.scrollable_frame
    
    def on_canvas_configure(self, event):
        """Handle canvas resize"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def bind_mousewheel(self):
        """Bind mouse wheel scrolling"""
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def bind_to_mousewheel(event):
            self.canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        def unbind_from_mousewheel(event):
            self.canvas.unbind_all("<MouseWheel>")
        
        self.canvas.bind('<Enter>', bind_to_mousewheel)
        self.canvas.bind('<Leave>', unbind_from_mousewheel)


class ModernProgressBar:
    """Enhanced progress bar với label"""
    
    def __init__(self, parent, settings=None):
        self.settings = settings or {}
        
        # Container
        self.container = tk.Frame(parent, bg=getattr(settings, 'CARD_BG', '#ffffff'))
        
        # Progress variable
        self.progress_var = tk.DoubleVar()
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            self.container,
            variable=self.progress_var,
            maximum=100,
            length=400
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 5))
        
        # Progress label
        self.progress_label = tk.Label(
            self.container,
            text="0%",
            font=(getattr(settings, 'FONT_FAMILY', 'Segoe UI'), 9),
            bg=getattr(settings, 'CARD_BG', '#ffffff'),
            fg=getattr(settings, 'TEXT_MUTED', '#6c757d')
        )
        self.progress_label.pack()
    
    def pack(self, **kwargs):
        self.container.pack(**kwargs)
    
    def grid(self, **kwargs):
        self.container.grid(**kwargs)
    
    def set_progress(self, value):
        """Set progress value (0-100)"""
        self.progress_var.set(value)
        self.progress_label.config(text=f"{int(value)}%")
    
    def reset(self):
        """Reset progress"""
        self.progress_var.set(0)
        self.progress_label.config(text="0%")


# Utility function để tạo page template
def create_page_template(parent, title, settings):
    """Template function để tạo page với structure chuẩn"""
    
    # Scrollable container
    scroll_frame = EnhancedScrollableFrame(parent, settings)
    scroll_frame.pack(fill=tk.BOTH, expand=True)
    
    # Content frame
    content_frame = tk.Frame(scroll_frame.get_frame(), bg=settings.BG_COLOR)
    content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
    
    # Header
    header_card = ModernCard(content_frame, title, settings.ACCENT_COLOR, settings)
    header_card.pack(fill=tk.X, pady=(0, 20))
    
    return content_frame, header_card