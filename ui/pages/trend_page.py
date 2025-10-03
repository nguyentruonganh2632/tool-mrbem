"""
Trend Page - Nghiên cứu xu hướng
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.trend_scraper import TrendScraper


class TrendPage:
    """Page Nghiên cứu Trend"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.scraper = TrendScraper()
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
        header_card = Card(content, title="🔥 Nghiên Cứu Xu Hướng", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Khám Phá Các Trend Đang Hot Trên TikTok",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Search card
        search_card = Card(content, title="🔍 Tìm kiếm", settings=self.settings)
        search_card.pack(fill=tk.X, pady=(0, 10))
        
        search_frame = tk.Frame(search_card, bg=self.settings.CARD_BG)
        search_frame.pack(pady=15, padx=20, fill=tk.X)
        
        # Row 1: Region
        region_frame = tk.Frame(search_frame, bg=self.settings.CARD_BG)
        region_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            region_frame,
            text="Khu vực:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            width=12,
            anchor="w"
        ).pack(side=tk.LEFT, padx=5)
        
        self.region = tk.StringVar(value="🇻🇳 Việt Nam")
        regions = [
            "🇻🇳 Việt Nam",
            "🇺🇸 Hoa Kỳ",
            "🇹🇭 Thái Lan",
            "🇮🇩 Indonesia",
            "🌍 Toàn cầu"
        ]
        region_menu = tk.OptionMenu(region_frame, self.region, *regions)
        region_menu.config(
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR,
            highlightthickness=0,
            relief=tk.FLAT,
            width=20
        )
        region_menu["menu"].config(
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            activebackground=self.settings.ACCENT_COLOR,
            activeforeground=self.settings.FG_COLOR
        )
        region_menu.pack(side=tk.LEFT, padx=5)
        
        # Row 2: Trend Type
        type_frame = tk.Frame(search_frame, bg=self.settings.CARD_BG)
        type_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            type_frame,
            text="Loại xu hướng:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            width=12,
            anchor="w"
        ).pack(side=tk.LEFT, padx=5)
        
        self.trend_type = tk.StringVar(value="hashtag")
        trend_types = [
            ("hashtag", "#️⃣ Hashtag"),
            ("sound", "🎵 Âm thanh"),
            ("effect", "✨ Hiệu ứng")
        ]
        for value, label in trend_types:
            tk.Radiobutton(
                type_frame,
                text=label,
                variable=self.trend_type,
                value=value,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR,
                indicatoron=1
            ).pack(side=tk.LEFT, padx=8)
        
        RoundedButton(
            search_card,
            text="🔍 Tìm Kiếm Xu Hướng",
            command=self.search_trends,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(pady=(0, 15))
        
        # Results card
        result_card = Card(content, title="📊 Kết quả", settings=self.settings)
        result_card.pack(fill=tk.BOTH, expand=True)
        
        self.result_text = ScrollableText(result_card, height=15, settings=self.settings)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def search_trends(self):
        """Tìm kiếm trend"""
        result = self.scraper.search(
            region=self.region.get(),
            trend_type=self.trend_type.get()
        )
        
        if result["success"]:
            self.result_text.delete("1.0", tk.END)
            trends = result["data"]["trends"]
            
            self.result_text.insert(tk.END, f"🔥 TOP TRENDS - {self.region.get()} - {self.trend_type.get().upper()}\n")
            self.result_text.insert(tk.END, "=" * 60 + "\n\n")
            
            for i, trend in enumerate(trends, 1):
                self.result_text.insert(tk.END, f"{i}. {trend['name']}\n")
                self.result_text.insert(tk.END, f"   👀 Views: {trend.get('views', 'N/A')}\n")
                self.result_text.insert(tk.END, f"   📈 Trend Score: {trend.get('score', 'N/A')}\n")
                self.result_text.insert(tk.END, "\n")
        else:
            messagebox.showerror("Lỗi", result["error"])
