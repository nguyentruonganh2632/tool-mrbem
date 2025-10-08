"""
Enhanced TTS Page - Beautiful UI with scroll and modern design
"""
import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext, ttk
import threading
import os
from datetime import datetime
from core.advanced_tts import AdvancedTTS


class TTSPage:
    """Enhanced TTS Page with beautiful UI and scrolling"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.tts = AdvancedTTS()
        self.current_audio = None
        self.placeholder_active = True
        self.voice_mapping = {}  # Map display name to voice ID
        self.create_enhanced_ui()
    
    def create_enhanced_ui(self):
        """Tạo giao diện đẹp với cuộn trang"""
        # Main container với canvas để cuộn
        self.main_container = tk.Frame(self.parent, bg=self.settings.BG_COLOR)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Canvas và scrollbar
        self.canvas = tk.Canvas(
            self.main_container, 
            bg=self.settings.BG_COLOR, 
            highlightthickness=0,
            bd=0
        )
        
        self.scrollbar = tk.Scrollbar(
            self.main_container, 
            orient="vertical", 
            command=self.canvas.yview,
            width=16,
            bg=self.settings.CARD_BG,
            troughcolor=self.settings.BG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            bd=0
        )
        
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.settings.BG_COLOR)
        
        # Configure scroll region
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        # Create window in canvas
        self.canvas_frame = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        # Configure canvas scrolling
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Pack canvas and scrollbar
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Bind canvas resize
        self.canvas.bind('<Configure>', self.on_canvas_configure)
        
        # Mouse wheel scrolling
        self.bind_mousewheel()
        
        # Main content frame với padding đẹp
        content_frame = tk.Frame(self.scrollable_frame, bg=self.settings.BG_COLOR)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Header Section với style đẹp
        self.create_header(content_frame)
        
        # Input Section với card design
        self.create_input_section(content_frame)
        
        # Settings Section với modern layout
        self.create_settings_section(content_frame)
        
        # Control Section với action buttons
        self.create_control_section(content_frame)
        
        # Footer với thông tin
        self.create_footer(content_frame)
        
        # Load initial data
        self.load_voices()
    
    def create_header(self, parent):
        """Tạo header đẹp"""
        header_frame = tk.Frame(parent, bg=self.settings.BG_COLOR)
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Title với gradient effect (simulation)
        title_container = tk.Frame(header_frame, bg=self.settings.CARD_BG, relief=tk.FLAT, bd=0)
        title_container.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(
            title_container,
            text="🎵 Chuyển Văn Bản Thành Giọng Nói - AI",
            font=(self.settings.FONT_EMOJI, 24, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        )
        title_label.pack(pady=15)
        
        # Subtitle
        subtitle_label = tk.Label(
            header_frame,
            text="Chuyển đổi văn bản thành giọng nói tự nhiên với MrBem.Shop Tools",
            font=(self.settings.FONT_FAMILY, 11),
            bg=self.settings.BG_COLOR,
            fg=self.settings.TEXT_MUTED
        )
        subtitle_label.pack()
        
        # Divider line
        divider = tk.Frame(header_frame, height=2, bg=self.settings.ACCENT_COLOR)
        divider.pack(fill=tk.X, pady=15)
    
    def create_input_section(self, parent):
        """Tạo phần nhập văn bản đẹp"""
        input_card = tk.Frame(parent, bg=self.settings.CARD_BG, relief=tk.SOLID, bd=1)
        input_card.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Card header
        header = tk.Frame(input_card, bg=self.settings.ACCENT_COLOR, height=40)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📝 Nhập Văn Bản",
            font=(self.settings.FONT_EMOJI, 12, "bold"),
            bg=self.settings.ACCENT_COLOR,
            fg="white"
        ).pack(side=tk.LEFT, padx=15, pady=8)
        
        # Character counter
        self.char_counter = tk.Label(
            header,
            text="0 / 10000 ký tự (Edge TTS)",
            font=(self.settings.FONT_FAMILY, 9),
            bg=self.settings.ACCENT_COLOR,
            fg="white"
        )
        self.char_counter.pack(side=tk.RIGHT, padx=15, pady=8)
        
        # Text input container
        text_container = tk.Frame(input_card, bg=self.settings.CARD_BG)
        text_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Enhanced text area
        self.text_area = scrolledtext.ScrolledText(
            text_container,
            wrap=tk.WORD,
            height=10,
            font=(self.settings.FONT_FAMILY, 11),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            selectbackground=self.settings.ACCENT_COLOR,
            selectforeground="white",
            relief=tk.FLAT,
            bd=5,
            padx=10,
            pady=10
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        # Setup placeholder
        self.placeholder_text = "🎯 Mẹo: Sử dụng dấu câu để giọng đọc tự nhiên hơn!"
        self.setup_placeholder()
        
        # Bind events
        self.text_area.bind('<KeyRelease>', self.update_char_counter)
        self.text_area.bind('<Button-1>', self.update_char_counter)
    
    def setup_placeholder(self):
        """Setup placeholder với style đẹp"""
        self.text_area.insert("1.0", self.placeholder_text)
        self.text_area.config(fg=self.settings.TEXT_MUTED)
        self.placeholder_active = True
        
        def on_focus_in(event):
            if self.placeholder_active:
                self.text_area.delete("1.0", tk.END)
                self.text_area.config(fg=self.settings.FG_COLOR)
                self.placeholder_active = False
                self.update_char_counter()
        
        def on_focus_out(event):
            content = self.text_area.get("1.0", tk.END).strip()
            if not content:
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert("1.0", self.placeholder_text)
                self.text_area.config(fg=self.settings.TEXT_MUTED)
                self.placeholder_active = True
                self.update_char_counter()
        
        self.text_area.bind("<FocusIn>", on_focus_in)
        self.text_area.bind("<FocusOut>", on_focus_out)
    
    def create_settings_section(self, parent):
        """Tạo phần cài đặt với design hiện đại"""
        settings_card = tk.Frame(parent, bg=self.settings.CARD_BG, relief=tk.SOLID, bd=1)
        settings_card.pack(fill=tk.X, pady=(0, 20))
        
        # Card header
        header = tk.Frame(settings_card, bg=self.settings.SECONDARY_ACCENT, height=40)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="⚙️ Cài Đặt Voice",
            font=(self.settings.FONT_EMOJI, 12, "bold"),
            bg=self.settings.SECONDARY_ACCENT,
            fg="white"
        ).pack(side=tk.LEFT, padx=15, pady=8)
        
        # Settings content với responsive grid layout
        settings_content = tk.Frame(settings_card, bg=self.settings.CARD_BG)
        settings_content.pack(fill=tk.X, padx=25, pady=25)
        
        # Tạo 2 cột chính cho layout cân xứng
        left_column = tk.Frame(settings_content, bg=self.settings.CARD_BG)
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        right_column = tk.Frame(settings_content, bg=self.settings.CARD_BG)
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Language + Engine (Left Column)
        lang_engine_frame = tk.Frame(left_column, bg=self.settings.CARD_BG)
        lang_engine_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Language selection compact
        lang_group = tk.LabelFrame(
            lang_engine_frame,
            text="🌍 Ngôn Ngữ",
            font=(self.settings.FONT_EMOJI, 10, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            bd=1,
            relief=tk.SOLID
        )
        lang_group.pack(fill=tk.X, pady=(0, 10))
        
        lang_frame = tk.Frame(lang_group, bg=self.settings.CARD_BG)
        lang_frame.pack(fill=tk.X, padx=12, pady=8)
        
        self.language = tk.StringVar(value="vi")
        
        # Compact radio buttons
        self.create_radio_button(lang_frame, "Tiếng Việt", self.language, "vi", self.on_language_change)
        self.create_radio_button(lang_frame, "Tiếng Anh", self.language, "en", self.on_language_change)
        
        # Engine selection compact
        engine_group = tk.LabelFrame(
            lang_engine_frame,
            text="🚀 Mô Hình AI",
            font=(self.settings.FONT_EMOJI, 10, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            bd=1,
            relief=tk.SOLID
        )
        engine_group.pack(fill=tk.X)
        
        engine_frame = tk.Frame(engine_group, bg=self.settings.CARD_BG)
        engine_frame.pack(fill=tk.X, padx=12, pady=8)
        
        self.engine = tk.StringVar(value="edge")
        
        # Stack engine options vertically for better fit
        engine_option_1 = tk.Frame(engine_frame, bg=self.settings.CARD_BG)
        engine_option_1.pack(fill=tk.X, pady=(0, 5))
        self.create_radio_button(engine_option_1, "🌐 Google", self.engine, "gtts", self.on_engine_change)
        
        engine_option_2 = tk.Frame(engine_frame, bg=self.settings.CARD_BG)
        engine_option_2.pack(fill=tk.X)
        self.create_radio_button(engine_option_2, "🎭 Microsoft", self.engine, "edge", self.on_engine_change)
        
        # Voice + Speed (Right Column)
        # Voice selection với dropdown đẹp
        voice_group = tk.LabelFrame(
            right_column,
            text="🎤 Giọng Nói AI",
            font=(self.settings.FONT_EMOJI, 10, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            bd=1,
            relief=tk.SOLID
        )
        voice_group.pack(fill=tk.X, pady=(0, 15))
        
        voice_frame = tk.Frame(voice_group, bg=self.settings.CARD_BG)
        voice_frame.pack(fill=tk.X, padx=12, pady=8)
        
        self.voice = tk.StringVar()
        
        # Style cho combobox
        style = ttk.Style()
        style.configure('TCombobox', fieldbackground=self.settings.BG_COLOR)
        
        self.voice_combo = ttk.Combobox(
            voice_frame,
            textvariable=self.voice,
            state="readonly",
            font=(self.settings.FONT_FAMILY, 10),
            width=30,
            style='TCombobox'
        )
        self.voice_combo.pack(fill=tk.X)
        
        # Speed control với slider đẹp
        speed_group = tk.LabelFrame(
            right_column,
            text="⚡ Tốc Độ Phát Âm",
            font=(self.settings.FONT_EMOJI, 10, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            bd=1,
            relief=tk.SOLID
        )
        speed_group.pack(fill=tk.X)
        
        speed_frame = tk.Frame(speed_group, bg=self.settings.CARD_BG)
        speed_frame.pack(fill=tk.X, padx=12, pady=8)
        
        # Speed slider với labels
        self.speed = tk.DoubleVar(value=1.0)
        
        # Labels cho tốc độ (compact)
        speed_labels_frame = tk.Frame(speed_frame, bg=self.settings.CARD_BG)
        speed_labels_frame.pack(fill=tk.X, pady=(0, 3))
        
        tk.Label(
            speed_labels_frame,
            text="0.5x",
            font=(self.settings.FONT_FAMILY, 8),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.LEFT)
        
        self.speed_value_label = tk.Label(
            speed_labels_frame,
            text="1.0x (Bình thường)",
            font=(self.settings.FONT_FAMILY, 9, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        )
        self.speed_value_label.pack()
        
        tk.Label(
            speed_labels_frame,
            text="2.0x",
            font=(self.settings.FONT_FAMILY, 8),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.RIGHT)
        
        # Speed slider (compact)
        self.speed_scale = tk.Scale(
            speed_frame,
            from_=0.5,
            to=2.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            variable=self.speed,
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            highlightthickness=0,
            troughcolor=self.settings.BG_COLOR,
            sliderrelief=tk.FLAT,
            bd=0,
            font=(self.settings.FONT_FAMILY, 8),
            command=self.on_speed_change,
            showvalue=0,
            length=200
        )
        self.speed_scale.pack(fill=tk.X)
    
    def create_radio_button(self, parent, text, variable, value, command):
        """Tạo radio button với style đẹp"""
        rb_frame = tk.Frame(parent, bg=self.settings.CARD_BG)
        rb_frame.pack(side=tk.LEFT, padx=(0, 20), pady=5)
        
        rb = tk.Radiobutton(
            rb_frame,
            text=text,
            variable=variable,
            value=value,
            font=(self.settings.FONT_EMOJI, 10),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            selectcolor=self.settings.ACCENT_COLOR,
            activebackground=self.settings.CARD_BG,
            activeforeground=self.settings.ACCENT_COLOR,
            command=command,
            relief=tk.FLAT,
            bd=0
        )
        rb.pack()
        
        return rb
    
    def create_control_section(self, parent):
        """Tạo phần điều khiển với buttons đẹp"""
        control_card = tk.Frame(parent, bg=self.settings.CARD_BG, relief=tk.SOLID, bd=1)
        control_card.pack(fill=tk.X, pady=(0, 20))
        
        # Card header
        header = tk.Frame(control_card, bg=self.settings.SUCCESS_COLOR, height=40)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🎛️ Điều Khiển",
            font=(self.settings.FONT_EMOJI, 12, "bold"),
            bg=self.settings.SUCCESS_COLOR,
            fg="white"
        ).pack(side=tk.LEFT, padx=15, pady=8)
        
        # Status
        self.status_label = tk.Label(
            header,
            text="📋 Sẵn sàng tạo giọng nói",
            font=(self.settings.FONT_FAMILY, 10),
            bg=self.settings.SUCCESS_COLOR,
            fg="white"
        )
        self.status_label.pack(side=tk.RIGHT, padx=15, pady=8)
        
        # Control content với better spacing
        control_content = tk.Frame(control_card, bg=self.settings.CARD_BG)
        control_content.pack(fill=tk.X, padx=25, pady=25)
        
        # Main action button với shadow effect
        main_btn_container = tk.Frame(control_content, bg=self.settings.CARD_BG)
        main_btn_container.pack(fill=tk.X, pady=(0, 20))
        
        self.generate_btn = tk.Button(
            main_btn_container,
            text="🎵 TẠO GIỌNG NÓI",
            command=self.generate_speech,
            font=(self.settings.FONT_EMOJI, 14, "bold"),
            bg=self.settings.ACCENT_COLOR,
            fg="white",
            relief=tk.FLAT,
            bd=0,
            padx=40,
            pady=15,
            cursor="hand2",
            activebackground="#4a7c59",
            width=25
        )
        self.generate_btn.pack()
        
        # Secondary buttons với grid layout
        buttons_container = tk.Frame(control_content, bg=self.settings.CARD_BG)
        buttons_container.pack(fill=tk.X)
        
        # Configure grid weights cho responsive design
        buttons_container.grid_columnconfigure(0, weight=1)
        buttons_container.grid_columnconfigure(1, weight=1)
        buttons_container.grid_columnconfigure(2, weight=1)
        
        # Play button
        self.play_btn = tk.Button(
            buttons_container,
            text="▶️ Phát Audio",
            command=self.play_audio,
            font=(self.settings.FONT_EMOJI, 11, "bold"),
            bg=self.settings.SUCCESS_COLOR,
            fg="white",
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=10,
            state=tk.DISABLED,
            cursor="hand2",
            activebackground="#45a049",
            width=15
        )
        self.play_btn.grid(row=0, column=0, padx=(0, 8), sticky="ew")
        
        # Preview button
        self.preview_btn = tk.Button(
            buttons_container,
            text="🔊 Nghe Thử",
            command=self.preview_voice,
            font=(self.settings.FONT_EMOJI, 11, "bold"),
            bg=self.settings.WARNING_COLOR,
            fg="white",
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#e68900",
            width=15
        )
        self.preview_btn.grid(row=0, column=1, padx=4, sticky="ew")
        
        # Folder button
        folder_btn = tk.Button(
            buttons_container,
            text="📁 Mở Thư Mục",
            command=self.open_output_folder,
            font=(self.settings.FONT_EMOJI, 11, "bold"),
            bg=self.settings.BUTTON_COLOR,
            fg="white",
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=10,
            cursor="hand2",
            activebackground="#0056b3",
            width=15
        )
        folder_btn.grid(row=0, column=2, padx=(8, 0), sticky="ew")
        
        # Audio info
        self.audio_info = tk.Label(
            control_content,
            text="",
            font=(self.settings.FONT_FAMILY, 9),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.audio_info.pack(pady=(10, 0))
    
    def create_footer(self, parent):
        """Tạo footer với thông tin"""
        footer = tk.Frame(parent, bg=self.settings.BG_COLOR)
        footer.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(
            footer,
            text="💡 Mẹo: Sử dụng dấu câu và khoảng trắng để giọng đọc tự nhiên hơn",
            font=(self.settings.FONT_FAMILY, 9, "italic"),
            bg=self.settings.BG_COLOR,
            fg=self.settings.TEXT_MUTED
        ).pack()
    
    def on_canvas_configure(self, event):
        """Handle canvas resize"""
        self.canvas.itemconfig(self.canvas_frame, width=event.width)
    
    def bind_mousewheel(self):
        """Bind mouse wheel để cuộn"""
        def on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def bind_to_mousewheel(event):
            self.canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        def unbind_from_mousewheel(event):
            self.canvas.unbind_all("<MouseWheel>")
        
        self.canvas.bind('<Enter>', bind_to_mousewheel)
        self.canvas.bind('<Leave>', unbind_from_mousewheel)
    
    def update_char_counter(self, event=None):
        """Update character counter với màu sắc"""
        text = self.text_area.get("1.0", tk.END).strip()
        if self.placeholder_active:
            current_chars = 0
        else:
            current_chars = len(text)
        
        # Get limits
        engine = self.engine.get()
        if engine == "gtts":
            max_chars = 5000
            engine_name = "Google TTS"
        else:
            max_chars = 10000
            engine_name = "Edge TTS"
        
        counter_text = f"{current_chars} / {max_chars} ký tự ({engine_name})"
        
        # Color coding
        if current_chars > max_chars:
            color = "#FF5252"
        elif current_chars > max_chars * 0.9:
            color = "#FFD740"
        else:
            color = "white"
        
        self.char_counter.config(text=counter_text, fg=color)
    
    def on_language_change(self):
        """Handle language change"""
        self.load_voices()
        self.update_char_counter()
    
    def on_engine_change(self):
        """Handle engine change"""
        self.update_char_counter()
    
    def on_speed_change(self, value):
        """Handle speed change"""
        speed_value = float(value)
        if speed_value == 0.5:
            speed_text = "0.5x (Chậm)"
        elif speed_value == 1.0:
            speed_text = "1.0x (Bình thường)"
        elif speed_value == 1.5:
            speed_text = "1.5x (Nhanh)"
        elif speed_value == 2.0:
            speed_text = "2.0x (Rất nhanh)"
        else:
            speed_text = f"{speed_value}x"
        
        self.speed_value_label.config(text=speed_text)
    
    def load_voices(self):
        """Load voices cho ngôn ngữ được chọn"""
        try:
            language = self.language.get()
            voices = self.tts.get_available_voices(language)
            
            self.voice_mapping = {}  # Map display name to voice ID
            voice_list = []
            
            if voices:
                for voice in voices:
                    display_name = voice["name"]
                    voice_list.append(display_name)
                    self.voice_mapping[display_name] = voice["id"]
                    
                self.voice_combo['values'] = voice_list
                if voice_list:
                    self.voice_combo.current(0)
                    # Set display name, will get ID later
                    self.voice.set(voice_list[0])
            else:
                self.voice_combo['values'] = ["Không có giọng nói"]
                self.voice.set("Không có")
                self.voice_mapping = {}
        except Exception as e:
            print(f"Error loading voices: {e}")
            self.voice_mapping = {}
    
    def generate_speech(self):
        """Generate speech với UI đẹp"""
        text = self.text_area.get("1.0", tk.END).strip()
        if self.placeholder_active or not text:
            messagebox.showwarning("Cảnh báo", "⚠️ Vui lòng nhập văn bản cần chuyển đổi!")
            return
        
        # Check length
        engine = self.engine.get()
        max_chars = 5000 if engine == "gtts" else 10000
        
        if len(text) > max_chars:
            messagebox.showwarning("Cảnh báo", f"📏 Văn bản quá dài!\\nGiới hạn: {max_chars} ký tự\\nHiện tại: {len(text)} ký tự")
            return
        
        # Update UI
        self.generate_btn.config(state=tk.DISABLED, text="⏳ Đang xử lý...")
        self.status_label.config(text="🔄 Đang tạo giọng nói AI...")
        
        # Get voice ID from display name
        voice_display = self.voice.get()
        voice_id = self.voice_mapping.get(voice_display, voice_display)
        
        options = {
            "language": self.language.get(),
            "engine": self.engine.get(),
            "voice": voice_id,
            "speed": self.speed.get(),
            "output_format": "mp3"
        }
        
        def callback(result):
            self.parent.after(100, lambda: self.handle_generation_complete(result))
        
        self.tts.generate_speech(text, callback, **options)
    
    def handle_generation_complete(self, result):
        """Handle generation complete với dialog đẹp"""
        self.generate_btn.config(state=tk.NORMAL, text="🎵 TẠO GIỌNG NÓI")
        
        if result["success"]:
            try:
                # Custom dialog đẹp
                root = self.parent.winfo_toplevel()
                
                dialog = tk.Toplevel(root)
                dialog.title("💾 Lưu File Audio")
                dialog.geometry("450x200")
                dialog.transient(root)
                dialog.grab_set()
                dialog.resizable(False, False)
                
                # Center dialog
                dialog.geometry(f"+{root.winfo_rootx() + 100}+{root.winfo_rooty() + 100}")
                
                # Dialog content
                main_frame = tk.Frame(dialog, bg=self.settings.CARD_BG)
                main_frame.pack(fill=tk.BOTH, expand=True)
                
                # Header
                header = tk.Frame(main_frame, bg=self.settings.ACCENT_COLOR, height=50)
                header.pack(fill=tk.X)
                header.pack_propagate(False)
                
                tk.Label(
                    header, 
                    text="💾 Đặt tên file audio", 
                    font=(self.settings.FONT_EMOJI, 12, "bold"),
                    bg=self.settings.ACCENT_COLOR, 
                    fg="white"
                ).pack(pady=15)
                
                # Content
                content = tk.Frame(main_frame, bg=self.settings.CARD_BG)
                content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
                
                tk.Label(
                    content, 
                    text="📝 Nhập tên file (không cần .mp3):",
                    font=(self.settings.FONT_FAMILY, 10),
                    bg=self.settings.CARD_BG, 
                    fg=self.settings.FG_COLOR
                ).pack(anchor=tk.W, pady=(0, 10))
                
                filename_var = tk.StringVar(value=f"speech_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
                entry = tk.Entry(
                    content, 
                    textvariable=filename_var, 
                    width=40,
                    font=(self.settings.FONT_FAMILY, 11),
                    bg=self.settings.BG_COLOR,
                    fg=self.settings.FG_COLOR,
                    insertbackground=self.settings.ACCENT_COLOR,
                    relief=tk.FLAT,
                    bd=5
                )
                entry.pack(fill=tk.X, pady=(0, 20))
                entry.focus()
                entry.select_range(0, tk.END)
                
                result_var = tk.StringVar()
                
                def ok_clicked():
                    result_var.set(filename_var.get())
                    dialog.destroy()
                
                def cancel_clicked():
                    result_var.set("")
                    dialog.destroy()
                
                # Buttons
                button_frame = tk.Frame(content, bg=self.settings.CARD_BG)
                button_frame.pack(fill=tk.X)
                
                ok_btn = tk.Button(
                    button_frame, 
                    text="✅ Lưu", 
                    command=ok_clicked,
                    bg=self.settings.SUCCESS_COLOR,
                    fg="white",
                    font=(self.settings.FONT_FAMILY, 10, "bold"),
                    relief=tk.FLAT,
                    bd=0,
                    padx=20,
                    pady=5
                )
                ok_btn.pack(side=tk.RIGHT, padx=(10, 0))
                
                cancel_btn = tk.Button(
                    button_frame, 
                    text="❌ Hủy", 
                    command=cancel_clicked,
                    bg=self.settings.ERROR_COLOR,
                    fg="white",
                    font=(self.settings.FONT_FAMILY, 10, "bold"),
                    relief=tk.FLAT,
                    bd=0,
                    padx=20,
                    pady=5
                )
                cancel_btn.pack(side=tk.RIGHT)
                
                # Bindings
                entry.bind('<Return>', lambda e: ok_clicked())
                dialog.bind('<Escape>', lambda e: cancel_clicked())
                
                dialog.wait_window()
                
                custom_name = result_var.get().strip()
                
                if custom_name:
                    if custom_name.endswith('.mp3'):
                        custom_name = custom_name[:-4]
                    
                    original_path = result["audio_path"]
                    new_filename = f"{custom_name}.mp3"
                    new_path = os.path.join(os.path.dirname(original_path), new_filename)
                    
                    try:
                        os.rename(original_path, new_path)
                        self.current_audio = new_path
                        final_path = new_path
                    except:
                        self.current_audio = original_path
                        final_path = original_path
                else:
                    self.current_audio = result["audio_path"]
                    final_path = result["audio_path"]
                
                # Update UI
                filename = os.path.basename(final_path)
                self.status_label.config(text="✅ Tạo thành công!")
                self.play_btn.config(state=tk.NORMAL)
                self.audio_info.config(text=f"🎵 {filename} | {result.get('engine', '').upper()}")
                
                messagebox.showinfo("🎉 Thành công", f"✅ Đã tạo file audio:\\n📁 {filename}")
                
            except Exception as e:
                print(f"Dialog error: {e}")
                self.current_audio = result["audio_path"]
                self.status_label.config(text="✅ Tạo thành công!")
                self.play_btn.config(state=tk.NORMAL)
                messagebox.showinfo("🎉 Thành công", "✅ Đã tạo file audio thành công!")
        else:
            self.status_label.config(text="❌ Lỗi tạo giọng nói")
            messagebox.showerror("❌ Lỗi", f"Không thể tạo giọng nói:\\n{result.get('error', 'Unknown error')}")
    
    def preview_voice(self):
        """Preview giọng nói"""
        language = self.language.get()
        sample_text = "Xin chào! Tôi là giọng nói AI. Đây là bản demo." if language == "vi" else "Hello! I am an AI voice. This is a demo."
        
        self.preview_btn.config(state=tk.DISABLED, text="🔊 Đang tạo...")
        
        # Get voice ID from display name for preview
        voice_display = self.voice.get()
        voice_id = self.voice_mapping.get(voice_display, voice_display)
        
        options = {
            "language": language,
            "engine": self.engine.get(),
            "voice": voice_id,
            "speed": self.speed.get(),
            "output_format": "mp3"
        }
        
        def preview_callback(result):
            self.preview_btn.config(state=tk.NORMAL, text="🔊 Nghe Thử")
            if result["success"]:
                try:
                    import pygame
                    pygame.mixer.init()
                    pygame.mixer.music.load(result["audio_path"])
                    pygame.mixer.music.play()
                    self.status_label.config(text="🔊 Đang phát demo...")
                except:
                    pass
        
        self.tts.generate_speech(sample_text, preview_callback, **options)
    
    def play_audio(self):
        """Phát audio"""
        if self.current_audio and os.path.exists(self.current_audio):
            try:
                import pygame
                pygame.mixer.init()
                pygame.mixer.music.load(self.current_audio)
                pygame.mixer.music.play()
                self.status_label.config(text="🔊 Đang phát audio...")
            except Exception as e:
                messagebox.showerror("❌ Lỗi", f"Không thể phát audio:\\n{e}")
    
    def open_output_folder(self):
        """Mở thư mục output"""
        try:
            output_dir = self.tts.get_output_directory()
            os.startfile(output_dir)
        except Exception as e:
            messagebox.showerror("❌ Lỗi", f"Không thể mở thư mục:\\n{e}")