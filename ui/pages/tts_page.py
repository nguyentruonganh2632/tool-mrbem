"""
TTS Page - Text to Speech
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.text_to_speech import TextToSpeech
from utils import FileHandler


class TTSPage:
    """Page Text to Speech"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.tts = TextToSpeech()
        self.audio_path = None
        self.create_ui()
    
    def create_ui(self):
        """Tạo giao diện với scroll"""
        # SCROLLABLE container
        scroll_container = ScrollableContainer(self.parent, settings=self.settings)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        container = scroll_container.get_frame()
        container.configure(bg=self.settings.BG_COLOR)
        
        # Padding frame
        content = tk.Frame(container, bg=self.settings.BG_COLOR)
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Header
        header_card = Card(content, title="🔊 Text → Giọng Nói", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Chuyển Văn Bản Thành Giọng Nói Cho Video",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Input card
        input_card = Card(content, title="📝 Văn Bản Đầu Vào", settings=self.settings)
        input_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.input_text = ScrollableText(input_card, height=8, settings=self.settings)
        self.input_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
        
        # Placeholder text
        self.placeholder = " Nhập Văn Bản Cần Chuyển Thành Giọng Nói..."
        self.input_text.insert("1.0", self.placeholder)
        self.input_text.config(fg=self.settings.TEXT_MUTED)
        
        # Bind events for placeholder
        def on_focus_in(event):
            if self.input_text.get("1.0", "end-1c") == self.placeholder:
                self.input_text.delete("1.0", tk.END)
                self.input_text.config(fg=self.settings.FG_COLOR)
        
        def on_focus_out(event):
            if not self.input_text.get("1.0", "end-1c").strip():
                self.input_text.insert("1.0", self.placeholder)
                self.input_text.config(fg=self.settings.TEXT_MUTED)
        
        self.input_text.bind("<FocusIn>", on_focus_in)
        self.input_text.bind("<FocusOut>", on_focus_out)
        
        # Settings
        settings_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        settings_frame.pack(pady=(0, 15), padx=20)
        
        # Language
        tk.Label(
            settings_frame,
            text="Ngôn ngữ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            width=10,
            anchor="w"
        ).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        self.language = tk.StringVar(value="vi")
        lang_options = {
            "vi": "🇻🇳 Tiếng Việt",
            "en": "🇺🇸 English",
            "ja": "🇯🇵 日本語",
            "ko": "🇰🇷 한국어",
            "zh": "🇨🇳 中文"
        }
        lang_menu = tk.OptionMenu(settings_frame, self.language, *lang_options.keys())
        lang_menu.config(
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR,
            highlightthickness=0,
            relief=tk.FLAT,
            width=15
        )
        lang_menu["menu"].config(
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR
        )
        lang_menu.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        # Speed
        tk.Label(
            settings_frame,
            text="Tốc độ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            width=10,
            anchor="w"
        ).grid(row=0, column=2, padx=10, pady=5, sticky="w")
        
        self.speed = tk.DoubleVar(value=1.0)
        speed_scale = tk.Scale(
            settings_frame,
            from_=0.5,
            to=2.0,
            resolution=0.1,
            orient=tk.HORIZONTAL,
            variable=self.speed,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            highlightthickness=0,
            troughcolor=self.settings.BG_COLOR,
            activebackground=self.settings.ACCENT_COLOR
        )
        speed_scale.grid(row=0, column=3, padx=5, pady=5, sticky="ew")
        
        # Engine
        tk.Label(
            settings_frame,
            text="Công cụ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            width=10,
            anchor="w"
        ).grid(row=1, column=0, padx=10, pady=5, sticky="w")
        
        self.engine = tk.StringVar(value="gtts")
        engines = [
            ("gtts", "🌐 Google TTS"),
            ("pyttsx3", "💻 Pyttsx3")
        ]
        for i, (value, label) in enumerate(engines):
            tk.Radiobutton(
                settings_frame,
                text=label,
                variable=self.engine,
                value=value,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR,
                indicatoron=1
            ).grid(row=1, column=1+i, padx=10, pady=5, sticky="w")
        
        # Configure grid weights
        settings_frame.columnconfigure(1, weight=1)
        settings_frame.columnconfigure(3, weight=1)
        
        # Generate button
        RoundedButton(
            input_card,
            text="🎵 Tạo Giọng Nói",
            command=self.generate_speech,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(pady=(0, 15))
        
        # Status
        self.status_label = tk.Label(
            input_card,
            text="⏸️ Sẵn sàng",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.status_label.pack(pady=(0, 15))
        
        # Output card
        output_card = Card(content, title="🎧 Kết quả", settings=self.settings)
        output_card.pack(fill=tk.X)
        
        self.result_label = tk.Label(
            output_card,
            text="Chưa có file audio",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.result_label.pack(pady=15)
        
        action_frame = tk.Frame(output_card, bg=self.settings.CARD_BG)
        action_frame.pack(pady=(0, 15))
        
        self.save_btn = RoundedButton(
            action_frame,
            text="💾 Lưu File",
            command=self.save_audio,
            settings=self.settings,
            state=tk.DISABLED
        )
        self.save_btn.pack(side=tk.LEFT, padx=5)
    
    def generate_speech(self):
        """Tạo giọng nói"""
        text = self.input_text.get("1.0", tk.END).strip()
        if not text or text == self.placeholder:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập văn bản!")
            return
        
        self.status_label.config(
            text="⏳ Đang tạo giọng nói...",
            fg=self.settings.WARNING_COLOR
        )
        
        def callback(result):
            if result["success"]:
                self.audio_path = result["audio_path"]
                self.result_label.config(
                    text=f"✅ Đã tạo: {result['audio_path']}",
                    fg=self.settings.SUCCESS_COLOR
                )
                self.status_label.config(
                    text="✅ Hoàn thành!",
                    fg=self.settings.SUCCESS_COLOR
                )
                self.save_btn.config(state=tk.NORMAL)
                messagebox.showinfo("Thành công", f"Đã tạo file audio tại:\n{result['audio_path']}")
            else:
                self.status_label.config(
                    text="❌ Lỗi",
                    fg=self.settings.ERROR_COLOR
                )
                messagebox.showerror("Lỗi", result["error"])
        
        self.tts.generate(
            text=text,
            callback=callback,
            language=self.language.get(),
            speed=self.speed.get(),
            engine=self.engine.get()
        )
    
    def save_audio(self):
        """Lưu file audio"""
        if self.audio_path:
            FileHandler.save_audio(self.audio_path)
