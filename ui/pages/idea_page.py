"""
Idea Page - Tạo ý tưởng nội dung
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.idea_generator import IdeaGenerator


class IdeaPage:
    """Page Tạo Ý Tưởng"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.generator = IdeaGenerator()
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
        header_card = Card(content, title="💡 Tạo Ý Tưởng Nội Dung", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Gợi Ý Các Ý Tưởng Video Hấp Dẫn Cho TikTok",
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
            text="Từ khóa:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.keyword_entry = tk.Entry(
            input_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            width=35,
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.FG_COLOR,
            relief=tk.FLAT,
            bd=2
        )
        self.keyword_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        # Placeholder cho keyword
        self.keyword_placeholder = " Ví Dụ: Làm Đẹp, Du Lịch, Ẩm Thực..."
        self.keyword_entry.insert(0, self.keyword_placeholder)
        self.keyword_entry.config(fg=self.settings.TEXT_MUTED)
        
        def keyword_focus_in(event):
            if self.keyword_entry.get() == self.keyword_placeholder:
                self.keyword_entry.delete(0, tk.END)
                self.keyword_entry.config(fg=self.settings.FG_COLOR)
        
        def keyword_focus_out(event):
            if not self.keyword_entry.get().strip():
                self.keyword_entry.insert(0, self.keyword_placeholder)
                self.keyword_entry.config(fg=self.settings.TEXT_MUTED)
        
        self.keyword_entry.bind("<FocusIn>", keyword_focus_in)
        self.keyword_entry.bind("<FocusOut>", keyword_focus_out)
        
        tk.Label(
            input_frame,
            text="Thể loại:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        
        self.category = tk.StringVar(value="🎨 Làm đẹp")
        categories = [
            "🎨 Làm đẹp",
            "🍔 Ẩm thực",
            "✈️ Du lịch",
            "👗 Thời trang",
            "💪 Thể thao & Sức khỏe",
            "📚 Giáo dục",
            "🎮 Giải trí",
            "💼 Kinh doanh",
            "💻 Công nghệ",
            "🏠 Lifestyle",
            "🎭 Review sản phẩm",
            "🎬 Phim ảnh",
            "🎵 Âm nhạc",
            "🐾 Thú cưng",
            "👶 Gia đình & Trẻ em",
            "🌱 Môi trường",
            "💰 Tài chính",
            "🎨 Nghệ thuật & DIY"
        ]
        category_menu = tk.OptionMenu(input_frame, self.category, *categories)
        category_menu.config(
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR,
            highlightthickness=0,
            relief=tk.FLAT,
            width=30
        )
        category_menu["menu"].config(
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR
        )
        category_menu.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        
        # Configure grid weights for better resizing
        input_frame.columnconfigure(1, weight=1)
        
        RoundedButton(
            input_card,
            text="✨ Tạo Ý Tưởng",
            command=self.generate_ideas,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(pady=(0, 15))
        
        # Output card
        output_card = Card(content, title="💡 Ý tưởng", settings=self.settings)
        output_card.pack(fill=tk.BOTH, expand=True)
        
        self.output_text = ScrollableText(output_card, height=15, settings=self.settings)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def generate_ideas(self):
        """Tạo ý tưởng"""
        keyword = self.keyword_entry.get().strip()
        if not keyword or keyword == self.keyword_placeholder:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập từ khóa!")
            return
        
        result = self.generator.generate(
            keyword=keyword,
            category=self.category.get()
        )
        
        if result["success"]:
            self.output_text.delete("1.0", tk.END)
            ideas = result["data"]["ideas"]
            
            self.output_text.insert(tk.END, f"💡 Ý TƯỞNG VỀ: {keyword.upper()}\n")
            self.output_text.insert(tk.END, "=" * 60 + "\n\n")
            
            for i, idea in enumerate(ideas, 1):
                self.output_text.insert(tk.END, f"💡 Ý Tưởng #{i}: {idea['title']}\n")
                self.output_text.insert(tk.END, f"\n📝 Mô tả:\n{idea['description']}\n")
                self.output_text.insert(tk.END, f"\n🎯 Hook: {idea.get('hook', 'N/A')}\n")
                self.output_text.insert(tk.END, f"⏱️ Độ dài gợi ý: {idea.get('duration', 'N/A')}\n")
                self.output_text.insert(tk.END, "\n" + "-" * 60 + "\n\n")
        else:
            messagebox.showerror("Lỗi", result["error"])
