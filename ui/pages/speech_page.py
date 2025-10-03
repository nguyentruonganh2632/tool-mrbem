"""
Speech Page - Chuyển giọng nói thành text
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.speech_recognition import SpeechRecognizer
from utils import ClipboardHelper, FileHandler


class SpeechPage:
    """Page Speech to Text"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.recognizer = SpeechRecognizer()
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
        
        # Header card
        header_card = Card(content, title="🎤 Giọng Nói → Text", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Chuyển Đổi Giọng Nói Thành Văn Bản Cho Kịch Bản Video",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Control card
        control_card = Card(content, title="🎙️ Thu âm", settings=self.settings)
        control_card.pack(fill=tk.X, pady=(0, 10))
        
        # Status
        self.status_label = tk.Label(
            control_card,
            text="⏸️ Chưa Bắt Đầu",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.status_label.pack(pady=10)
        
        # Buttons
        btn_frame = tk.Frame(control_card, bg=self.settings.CARD_BG)
        btn_frame.pack(pady=(0, 15))
        
        self.start_btn = RoundedButton(
            btn_frame,
            text="🔴 Bắt Đầu Thu",
            command=self.start_recording,
            bg=self.settings.SUCCESS_COLOR,
            settings=self.settings
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = RoundedButton(
            btn_frame,
            text="⏹️ Dừng",
            command=self.stop_recording,
            bg=self.settings.ERROR_COLOR,
            settings=self.settings,
            state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        # Language selection
        lang_frame = tk.Frame(control_card, bg=self.settings.CARD_BG)
        lang_frame.pack(pady=(0, 15))
        
        tk.Label(
            lang_frame,
            text="Ngôn ngữ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=10)
        
        self.language = tk.StringVar(value="vi-VN")
        for code, label in self.settings.SPEECH_LANGUAGES.items():
            tk.Radiobutton(
                lang_frame,
                text=label,
                variable=self.language,
                value=code,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG
            ).pack(side=tk.LEFT, padx=5)
        
        # Output card
        output_card = Card(content, title="📝 Văn bản", settings=self.settings)
        output_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.output_text = ScrollableText(output_card, height=12, settings=self.settings)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))
        
        # Action buttons
        action_frame = tk.Frame(output_card, bg=self.settings.CARD_BG)
        action_frame.pack(pady=(0, 15))
        
        RoundedButton(
            action_frame,
            text="📋 Sao chép",
            command=self.copy_text,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        RoundedButton(
            action_frame,
            text="💾 Lưu File",
            command=self.save_text,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        RoundedButton(
            action_frame,
            text="🗑️ Xóa",
            command=lambda: self.output_text.delete("1.0", tk.END),
            bg=self.settings.ERROR_COLOR,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
    
    def start_recording(self):
        """Bắt đầu thu âm"""
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.status_label.config(
            text="🔴 Đang thu âm...",
            fg=self.settings.ERROR_COLOR
        )
        
        def callback(result):
            if result["success"]:
                self.output_text.insert(tk.END, result["text"] + " ")
                self.status_label.config(
                    text="✅ Hoàn thành!",
                    fg=self.settings.SUCCESS_COLOR
                )
                messagebox.showinfo("Thành công", f"Đã nhận diện: {result['text'][:50]}...")
            else:
                self.status_label.config(
                    text="❌ Lỗi",
                    fg=self.settings.ERROR_COLOR
                )
                messagebox.showerror("Lỗi", result["error"])
            
            self.start_btn.config(state=tk.NORMAL)
            self.stop_btn.config(state=tk.DISABLED)
        
        self.recognizer.start_recording(
            callback=callback,
            language=self.language.get()
        )
    
    def stop_recording(self):
        """Dừng thu âm"""
        self.recognizer.stop_recording()
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_label.config(
            text="⏹️ Đã dừng",
            fg=self.settings.TEXT_MUTED
        )
    
    def copy_text(self):
        """Copy text"""
        text = self.output_text.get("1.0", tk.END).strip()
        ClipboardHelper.copy_to_clipboard(self.parent, text)
    
    def save_text(self):
        """Lưu text"""
        text = self.output_text.get("1.0", tk.END).strip()
        FileHandler.save_text(text, default_name="speech_text.txt")
