"""
Hashtag Page - Tối ưu hashtag
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.hashtag_optimizer import HashtagOptimizer
from utils import ClipboardHelper


class HashtagPage:
    """Page Tối Ưu Hashtag"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.optimizer = HashtagOptimizer()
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
        header_card = Card(content, title="#️⃣ Tối Ưu Hashtag", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Tạo Bộ Hashtag Hiệu Quả Cao Cho Video TikTok",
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
        self.topic_entry.grid(row=0, column=1, columnspan=4, padx=10, pady=10, sticky="ew")
        
        # Placeholder cho topic
        self.topic_placeholder = " Ví Dụ: Makeup Tutorial, Ẩm Thực Việt Nam..."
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
            text="Chiến lược:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        
        self.strategy = tk.StringVar(value="balanced")
        strategies = [
            ("balanced", "⚖️ Cân bằng"),
            ("viral", "🔥 Viral"),
            ("niche", "🎯 Niche"),
            ("trending", "📈 Trending")
        ]
        
        for i, (value, label) in enumerate(strategies):
            tk.Radiobutton(
                input_frame,
                text=label,
                variable=self.strategy,
                value=value,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR,
                indicatoron=1
            ).grid(row=1, column=1+i, padx=5, pady=10, sticky="w")
        
        # Configure grid weights
        input_frame.columnconfigure(1, weight=1)
        
        RoundedButton(
            input_card,
            text="✨ Tạo Hashtag",
            command=self.generate_hashtags,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(pady=(0, 15))
        
        # Output card
        output_card = Card(content, title="# Kết Quả", settings=self.settings)
        output_card.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.output_text = ScrollableText(output_card, height=12, settings=self.settings)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))
        
        action_frame = tk.Frame(output_card, bg=self.settings.CARD_BG)
        action_frame.pack(pady=(0, 15))
        
        RoundedButton(
            action_frame,
            text="📋 Sao Chép Hashtags",
            command=self.copy_hashtags,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
    
    def generate_hashtags(self):
        """Tạo Hashtag"""
        topic = self.topic_entry.get().strip()
        if not topic or topic == self.topic_placeholder:
            messagebox.showwarning("Cảnh Báo", "Vui Lòng Nhập Chủ Đề!")
            return
        
        result = self.optimizer.generate(
            topic=topic,
            strategy=self.strategy.get()
        )
        
        if result["success"]:
            hashtags = result["data"]["hashtags"]
            
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, f"# HASHTAGS VỀ: {topic.upper()}\n")
            self.output_text.insert(tk.END, f"Chiến lược: {self.strategy.get().upper()}\n")
            self.output_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Hashtag string to copy
            hashtag_str = " ".join([f"#{h['tag']}" for h in hashtags])
            self.output_text.insert(tk.END, f"📋 SAO CHÉP:\n{hashtag_str}\n\n")
            
            # Details
            self.output_text.insert(tk.END, "📊 CHI TIẾT:\n")
            for h in hashtags:
                self.output_text.insert(tk.END, f"\n#{h['tag']}\n")
                self.output_text.insert(tk.END, f"  👀 Views: {h.get('views', 'N/A')}\n")
                self.output_text.insert(tk.END, f"  📈 Difficulty: {h.get('difficulty', 'N/A')}\n")
                self.output_text.insert(tk.END, f"  🎯 Relevance: {h.get('relevance', 'N/A')}\n")
        else:
            messagebox.showerror("Lỗi", result["error"])
    
    def copy_hashtags(self):
        """Copy hashtags"""
        text = self.output_text.get("1.0", tk.END)
        # Extract only hashtag line
        for line in text.split("\n"):
            if line.startswith("#") and " " in line:
                ClipboardHelper.copy_to_clipboard(self.parent, line.strip())
                return
        messagebox.showwarning("Cảnh Báo", "Chưa Có Hashtag Để Sao Chép!")
