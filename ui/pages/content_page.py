"""
Content Page - Viết nội dung
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.content_writer import ContentWriter
from utils import ClipboardHelper, FileHandler


class ContentPage:
    """Page Viết Content"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.writer = ContentWriter()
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
        header_card = Card(content, title="✍️ Viết Caption & Script", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Tạo Caption và Script Chuyên Nghiệp Cho Video",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Input card
        input_card = Card(content, title="⚙️ Cấu Hình", settings=self.settings)
        input_card.pack(fill=tk.X, pady=(0, 10))
        
        input_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        input_frame.pack(pady=15)
        
        tk.Label(
            input_frame,
            text="Chủ đề:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.topic_entry = tk.Entry(
            input_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            width=45,
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.FG_COLOR,
            relief=tk.FLAT,
            bd=2
        )
        self.topic_entry.grid(row=0, column=1, columnspan=3, padx=10, pady=10, sticky="ew")
        
        # Placeholder cho topic
        self.topic_placeholder = " Ví Dụ: Tips Chăm Sóc Da Mùa Hè..."
        self.topic_entry.insert(0, self.topic_placeholder)
        self.topic_entry.config(fg=self.settings.TEXT_MUTED)
        
        def topic_focus_in(event):
            if self.topic_entry.get() == self.topic_placeholder:
                self.topic_entry.delete(0, tk.END)
                self.topic_entry.config(fg=self.settings.FG_COLOR)
        
        def topic_focus_out(event):
            if not self.topic_entry.get().strip():
                self.topic_entry.insert(0, self.topic_placeholder)
                self.topic_entry.config(fg=self.settings.TEXT_MUTED)
        
        self.topic_entry.bind("<FocusIn>", topic_focus_in)
        self.topic_entry.bind("<FocusOut>", topic_focus_out)
        
        tk.Label(
            input_frame,
            text="Loại:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        
        self.content_type = tk.StringVar(value="caption")
        content_types = [
            ("📝 Caption", "caption"),
            ("🎬 Script", "script"),
            ("📦 Cả hai", "both")
        ]
        for i, (label, value) in enumerate(content_types):
            tk.Radiobutton(
                input_frame,
                text=label,
                variable=self.content_type,
                value=value,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR,
                indicatoron=1
            ).grid(row=1, column=1+i, padx=5, pady=10, sticky="w")
        
        tk.Label(
            input_frame,
            text="Nền tảng:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=2, column=0, padx=10, pady=10, sticky="w")
        
        self.platform = tk.StringVar(value="📱 TikTok")
        platforms = [
            "📱 TikTok",
            "📷 Instagram Reels",
            "▶️ YouTube Shorts",
            "📘 Facebook Reels",
            "🎵 Douyin"
        ]
        platform_menu = tk.OptionMenu(input_frame, self.platform, *platforms)
        platform_menu.config(
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR,
            highlightthickness=0,
            relief=tk.FLAT,
            width=22
        )
        platform_menu["menu"].config(
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR
        )
        platform_menu.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
        
        tk.Label(
            input_frame,
            text="Phong cách:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=3, column=0, padx=10, pady=10, sticky="w")
        
        self.style = tk.StringVar(value="😄 Vui vẻ")
        styles = [
            "😄 Vui vẻ",
            "💼 Chuyên nghiệp",
            "🎉 Hài hước",
            "💯 Động viên",
            "🎓 Giáo dục",
            "❤️ Cảm động",
            "🔥 Trending",
            "✨ Sáng tạo"
        ]
        style_menu = tk.OptionMenu(input_frame, self.style, *styles)
        style_menu.config(
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR,
            highlightthickness=0,
            relief=tk.FLAT,
            width=22
        )
        style_menu["menu"].config(
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR
        )
        style_menu.grid(row=3, column=1, padx=10, pady=10, sticky="ew")
        
        # Configure grid weights for better resizing
        input_frame.columnconfigure(1, weight=1)
        
        RoundedButton(
            input_card,
            text="✨ Tạo Nội Dung",
            command=self.generate_content,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(pady=(0, 15))
        
        # Output card
        output_card = Card(content, title="📝 Kết quả", settings=self.settings)
        output_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.output_text = ScrollableText(output_card, height=12, settings=self.settings)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))
        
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
    
    def generate_content(self):
        """Tạo nội dung"""
        topic = self.topic_entry.get().strip()
        if not topic or topic == self.topic_placeholder:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập chủ đề!")
            return
        
        result = self.writer.generate(
            topic=topic,
            content_type=self.content_type.get(),
            platform=self.platform.get()
        )
        
        if result["success"]:
            content = result["data"]["content"]
            
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, f"📝 NỘI DUNG VỀ: {topic.upper()}\n")
            self.output_text.insert(tk.END, "=" * 60 + "\n\n")
            
            if self.content_type.get() in ["caption", "both"]:
                self.output_text.insert(tk.END, "📌 CAPTION:\n")
                self.output_text.insert(tk.END, content.get("caption", "") + "\n\n")
            
            if self.content_type.get() in ["script", "both"]:
                self.output_text.insert(tk.END, "🎬 SCRIPT:\n")
                self.output_text.insert(tk.END, content.get("script", "") + "\n\n")
        else:
            messagebox.showerror("Lỗi", result["error"])
    
    def copy_text(self):
        """Copy text"""
        text = self.output_text.get("1.0", tk.END).strip()
        ClipboardHelper.copy_to_clipboard(self.parent, text)
    
    def save_text(self):
        """Lưu text"""
        text = self.output_text.get("1.0", tk.END).strip()
        FileHandler.save_text(text, default_name="content.txt")
