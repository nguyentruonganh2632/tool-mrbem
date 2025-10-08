"""
Trang Chủ Enhanced - Modern Design với Beautiful Cards
"""
import tkinter as tk
from ui.components.modern_components import (
    EnhancedScrollableFrame, ModernCard, ModernButton, TwoColumnLayout
)


class HomePage:
    """Trang chủ với enhanced modern UI"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.create_enhanced_ui()
    
    def create_enhanced_ui(self):
        """Tạo giao diện hiện đại với scrolling"""
        # Scrollable container
        scroll_frame = EnhancedScrollableFrame(self.parent, self.settings)
        scroll_frame.pack(fill=tk.BOTH, expand=True)
        
        # Content frame
        content_frame = tk.Frame(scroll_frame.get_frame(), bg=self.settings.BG_COLOR)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Hero Section
        self.create_hero_section(content_frame)
        
        # Features Section  
        self.create_features_section(content_frame)
        
        # Stats Section
        self.create_stats_section(content_frame)
        
        # Quick Actions Section
        self.create_quick_actions_section(content_frame)
        
        # About Section
        self.create_about_section(content_frame)
    
    def create_hero_section(self, parent):
        """Tạo hero section đẹp"""
        hero_frame = tk.Frame(parent, bg=self.settings.BG_COLOR)
        hero_frame.pack(fill=tk.X, pady=(0, 40))
        
        # Hero card với gradient background simulation
        hero_card = ModernCard(hero_frame, "", self.settings.ACCENT_COLOR, self.settings)
        hero_card.pack(fill=tk.X)
        
        hero_content = hero_card.get_content_frame()
        
        # Main title
        title_frame = tk.Frame(hero_content, bg=self.settings.CARD_BG)
        title_frame.pack(fill=tk.X, pady=(20, 15))
        
        tk.Label(
            title_frame,
            text="🎬 MrBem.Shop",
            font=(self.settings.FONT_EMOJI, 32, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack()
        
        tk.Label(
            title_frame,
            text="Content Studio Pro",
            font=(self.settings.FONT_FAMILY, 20, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(pady=(5, 0))
        
        # Subtitle
        tk.Label(
            hero_content,
            text="🚀 Bộ Công Cụ Hỗ Trợ Sáng Tạo Nội Dung Chuyên Nghiệp",
            font=(self.settings.FONT_FAMILY, 14),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(pady=(0, 20))
        
        # Version info
        version_frame = tk.Frame(hero_content, bg=self.settings.CARD_BG)
        version_frame.pack(pady=(0, 20))
        
        version_badge = tk.Label(
            version_frame,
            text="✨ Version 1.0.1",
            font=(self.settings.FONT_EMOJI, 12, "bold"),
            bg=self.settings.SUCCESS_COLOR,
            fg="white",
            padx=15,
            pady=5,
            relief=tk.FLAT
        )
        version_badge.pack()
    
    def create_features_section(self, parent):
        """Tạo features section với modern cards"""
        # Section title
        section_title = tk.Frame(parent, bg=self.settings.BG_COLOR)
        section_title.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(
            section_title,
            text="✨ Tính Năng Chính",
            font=(self.settings.FONT_EMOJI, 18, "bold"),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR
        ).pack()
        
        # Features grid (2x3)
        features_container = tk.Frame(parent, bg=self.settings.BG_COLOR)
        features_container.pack(fill=tk.X, pady=(0, 30))
        
        # Row 1
        row1 = tk.Frame(features_container, bg=self.settings.BG_COLOR)
        row1.pack(fill=tk.X, pady=(0, 15))
        
        features_row1 = [
            {
                "icon": "📥",
                "title": "Tải Video Đa Nền Tảng",
                "desc": "Tải video từ TikTok, Instagram, Facebook, YouTube",
                "color": self.settings.PRIMARY_BLUE
            },
            {
                "icon": "🎤",
                "title": "Text to Speech AI",
                "desc": "Chuyển văn bản thành giọng nói tự nhiên",
                "color": self.settings.SUCCESS_COLOR
            },
            {
                "icon": "🎭",
                "title": "Phân Tích Xu Hướng",
                "desc": "Theo dõi và phân tích xu hướng nội dung",
                "color": self.settings.WARNING_COLOR
            }
        ]
        
        for i, feature in enumerate(features_row1):
            self.create_feature_card(row1, feature, i, 3)
        
        # Row 2
        row2 = tk.Frame(features_container, bg=self.settings.BG_COLOR)
        row2.pack(fill=tk.X)
        
        features_row2 = [
            {
                "icon": "💡",
                "title": "Ý Tưởng Nội Dung",
                "desc": "Tạo ý tưởng sáng tạo cho video TikTok",
                "color": self.settings.SECONDARY_ACCENT
            },
            {
                "icon": "📊",
                "title": "Phân Tích Hiệu Suất",
                "desc": "Đánh giá hiệu quả nội dung và hashtag",
                "color": "#9c27b0"
            },
            {
                "icon": "🎬",
                "title": "Studio Sáng Tạo",
                "desc": "Công cụ chỉnh sửa và tối ưu nội dung",
                "color": "#f44336"
            }
        ]
        
        for i, feature in enumerate(features_row2):
            self.create_feature_card(row2, feature, i, 3)
    
    def create_feature_card(self, parent, feature, index, total):
        """Tạo individual feature card"""
        # Calculate padding
        padx_left = 0 if index == 0 else 8
        padx_right = 0 if index == total - 1 else 8
        
        card_frame = tk.Frame(parent, bg=self.settings.BG_COLOR)
        card_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(padx_left, padx_right))
        
        # Feature card
        feature_card = ModernCard(card_frame, "", feature["color"], self.settings)
        feature_card.pack(fill=tk.BOTH, expand=True)
        
        content = feature_card.get_content_frame()
        
        # Icon
        tk.Label(
            content,
            text=feature["icon"],
            font=(self.settings.FONT_EMOJI, 36),
            bg=self.settings.CARD_BG,
            fg=feature["color"]
        ).pack(pady=(10, 15))
        
        # Title
        tk.Label(
            content,
            text=feature["title"],
            font=(self.settings.FONT_FAMILY, 13, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR,
            wraplength=200
        ).pack(pady=(0, 10))
        
        # Description
        tk.Label(
            content,
            text=feature["desc"],
            font=(self.settings.FONT_FAMILY, 10),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED,
            wraplength=180,
            justify=tk.CENTER
        ).pack(pady=(0, 20))
    
    def create_stats_section(self, parent):
        """Tạo stats section"""
        stats_card = ModernCard(parent, "📊 Thống Kê Sử Dụng", "#6c757d", self.settings)
        stats_card.pack(fill=tk.X, pady=(0, 30))
        
        stats_content = stats_card.get_content_frame()
        
        # Stats grid
        stats_frame = tk.Frame(stats_content, bg=self.settings.CARD_BG)
        stats_frame.pack(fill=tk.X, pady=10)
        
        stats_data = [
            ("🎯", "Tải Videos", "1,000+", self.settings.SUCCESS_COLOR),
            ("🗣️", "Tạo Giọng AI", "3,000+", self.settings.PRIMARY_BLUE),
            ("💡", "Tạo Ý Tưởng", "2,000+", self.settings.WARNING_COLOR),
            ("📈", "Phân Tích", "1,000+", self.settings.SECONDARY_ACCENT)
        ]
        
        for i, (icon, label, value, color) in enumerate(stats_data):
            stat_frame = tk.Frame(stats_frame, bg=self.settings.CARD_BG)
            stat_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
            
            # Stat container
            stat_container = tk.Frame(stat_frame, bg=color, relief=tk.FLAT, bd=0)
            stat_container.pack(fill=tk.X, pady=5)
            
            tk.Label(
                stat_container,
                text=icon,
                font=(self.settings.FONT_EMOJI, 24),
                bg=color,
                fg="white"
            ).pack(pady=(10, 5))
            
            tk.Label(
                stat_container,
                text=value,
                font=(self.settings.FONT_FAMILY, 16, "bold"),
                bg=color,
                fg="white"
            ).pack()
            
            tk.Label(
                stat_container,
                text=label,
                font=(self.settings.FONT_FAMILY, 10),
                bg=color,
                fg="white"
            ).pack(pady=(0, 10))
    
    def create_quick_actions_section(self, parent):
        """Tạo quick actions section"""
        actions_card = ModernCard(parent, "⚡ Thao Tác Nhanh", self.settings.ACCENT_COLOR, self.settings)
        actions_card.pack(fill=tk.X, pady=(0, 30))
        
        actions_content = actions_card.get_content_frame()
        
        # Actions grid  
        actions_frame = tk.Frame(actions_content, bg=self.settings.CARD_BG)
        actions_frame.pack(fill=tk.X, pady=20)
        
        # Configure grid
        for i in range(4):
            actions_frame.grid_columnconfigure(i, weight=1)
        
        actions = [
            ("📥 Tải Video", self.settings.PRIMARY_BLUE),
            ("🎤 Tạo Giọng Nói", self.settings.SUCCESS_COLOR),
            ("💡 Ý Tưởng Mới", self.settings.WARNING_COLOR),
            ("📊 Phân Tích", self.settings.SECONDARY_ACCENT)
        ]
        
        for i, (text, color) in enumerate(actions):
            action_btn = tk.Button(
                actions_frame,
                text=text,
                font=(self.settings.FONT_EMOJI, 11, "bold"),
                bg=color,
                fg="white",
                activebackground=color,
                relief=tk.FLAT,
                bd=0,
                padx=20,
                pady=15,
                cursor="hand2"
            )
            action_btn.grid(row=0, column=i, padx=8, sticky="ew")
    
    def create_about_section(self, parent):
        """Tạo about section"""
        about_card = ModernCard(parent, "ℹ️ Giới Thiệu", "#17a2b8", self.settings)
        about_card.pack(fill=tk.X)
        
        about_content = about_card.get_content_frame()
        
        # Two column layout
        two_col = TwoColumnLayout(about_content, self.settings)
        two_col.pack(fill=tk.X, pady=10)
        
        # Left: Info
        left_col = two_col.get_left_column()
        
        tk.Label(
            left_col,
            text="🎯 Về MrBem.Shop Tools",
            font=(self.settings.FONT_EMOJI, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        info_text = """MrBem.Shop Tools là bộ công cụ toàn diện giúp người sáng tạo nội dung:
        
• Tải video chất lượng cao đa nền tảng
• Tạo giọng nói AI tự nhiên với nhiều lựa chọn
• Phân tích xu hướng và hashtag hiệu quả  
• Sinh ý tưởng nội dung sáng tạo
• Tối ưu hóa hiệu suất video"""
        
        tk.Label(
            left_col,
            text=info_text,
            font=(self.settings.FONT_FAMILY, 10),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED,
            justify=tk.LEFT,
            wraplength=350
        ).pack(anchor="w")
        
        # Right: Contact
        right_col = two_col.get_right_column()
        
        tk.Label(
            right_col,
            text="📞 Liên Hệ & Hỗ Trợ",
            font=(self.settings.FONT_EMOJI, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        contact_info = [
            "🌐 Website: MrBem.Shop",
            "📧 Email: anh2632@gmail.com", 
            "📱 Telegram: @anh2632",
            "🔥 Facebook: facebook.com/nta.2632",
            "⚡ Version: 1.0.1"
        ]
        
        for info in contact_info:
            tk.Label(
                right_col,
                text=info,
                font=(self.settings.FONT_EMOJI, 10),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED
            ).pack(anchor="w", pady=2)
        
        # Footer
        footer_frame = tk.Frame(about_content, bg=self.settings.CARD_BG)
        footer_frame.pack(fill=tk.X, pady=(20, 0))
        
        tk.Label(
            footer_frame,
            text="💡 Được phát triển với ❤️ bởi MrBem.Shop ",
            font=(self.settings.FONT_EMOJI, 10, "italic"),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack()