import tkinter as tk
from ui.components import Card, ScrollableContainer

class HomePage:
    """Trang chủ"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.create_ui()
    
    def create_ui(self):
        scroll_container = ScrollableContainer(self.parent, settings=self.settings)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        container = scroll_container.get_frame()
        container.configure(bg=self.settings.BG_COLOR)
        
        outer_wrapper = tk.Frame(container, bg=self.settings.BG_COLOR)
        outer_wrapper.pack(fill=tk.X, pady=40)
        
        content = tk.Frame(outer_wrapper, bg=self.settings.BG_COLOR)
        content.pack(anchor="center", padx=50)
        
        header_container = tk.Frame(content, bg=self.settings.BG_COLOR)
        header_container.pack(pady=(0, 30), fill=tk.X)
        
        title = tk.Label(
            header_container,
            text="🎬 MrBem.Shop Content Studio",
            font=(self.settings.FONT_EMOJI, 28, "bold"),
            bg=self.settings.BG_COLOR,
            fg=self.settings.ACCENT_COLOR
        )
        title.pack(pady=(0, 10))
        
        subtitle = tk.Label(
            header_container,
            text="Bộ Công Cụ Hỗ Trợ Sáng Tạo Nội Dung TikTok Chuyên Nghiệp",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_MEDIUM),
            bg=self.settings.BG_COLOR,
            fg=self.settings.TEXT_MUTED
        )
        subtitle.pack()
        
        features_card = Card(content, title="✨ Tính Năng Chính", settings=self.settings)
        features_card.pack(fill=tk.X, pady=(0, 25))
        
        features = [
            ("🎤", "Giọng Nói → Text", "Chuyển đổi giọng nói thành văn bản"),
            ("🔊", "Text → Giọng Nói", "Tạo giọng đọc cho video"),
            ("🔥", "Nghiên Cứu Trend", "Phát hiện xu hướng mới nhất"),
            ("💡", "Ý Tưởng Nội Dung", "Gợi ý chủ đề hấp dẫn"),
            ("✍️", "Viết Caption", "Tạo caption chuyên nghiệp"),
            ("#️⃣", "Tối Ưu Hashtag", "Hashtag hiệu quả cao"),
            ("📊", "Phân Tích Video", "Đánh giá metadata video"),
        ]
        
        feature_frame = tk.Frame(features_card, bg=self.settings.CARD_BG)
        feature_frame.pack(fill=tk.X, padx=30, pady=20)
        
        feature_frame.grid_columnconfigure(0, weight=1, uniform="col")
        feature_frame.grid_columnconfigure(1, weight=1, uniform="col")
        
        rows = (len(features) + 1) // 2
        min_row_height = 95
        
        for r in range(rows):
            feature_frame.grid_rowconfigure(r, weight=1, minsize=min_row_height)
        
        for i, (icon, feat_title, desc) in enumerate(features):
            row = i // 2
            col = i % 2
            
            feature_item = tk.Frame(feature_frame, bg=self.settings.CARD_BG)
            feature_item.grid(row=row, column=col, padx=15, pady=8, sticky="nsew")
            
            feature_item.grid_columnconfigure(1, weight=1)
            
            icon_label = tk.Label(
                feature_item,
                text=icon,
                font=("Segoe UI Emoji", 28),  # Đổi font icon sang font hỗ trợ emoji
                bg=self.settings.CARD_BG,
                width=2,
                height=2
            )
            icon_label.grid(row=0, column=0, rowspan=2, sticky="nsw", padx=(0, 15))
            
            title_label = tk.Label(
                feature_item,
                text=feat_title,
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_MEDIUM, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                anchor="w",
                justify="left",
            )
            title_label.grid(row=0, column=1, sticky="nw", pady=(3, 0))
            
            desc_label = tk.Label(
                feature_item,
                text=desc,
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED,
                anchor="w",
                justify="left",
                wraplength=280,
            )
            desc_label.grid(row=1, column=1, sticky="nw")
        
        footer_container = tk.Frame(content, bg=self.settings.BG_COLOR)
        footer_container.pack(pady=(25, 0), fill=tk.X)
        
        footer = tk.Label(
            footer_container,
            text="💙Thiết Kế Bởi MrBem.Shop💙",
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.TEXT_MUTED
        )
        footer.pack()
