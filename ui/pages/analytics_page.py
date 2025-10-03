"""
Advanced Analytics Page
Tham khảo: VidIQ, Social Blade, Creator Studio Dashboard
"""
import tkinter as tk
from tkinter import messagebox, ttk
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.video_analyzer import VideoAnalyzer
from utils import FileHandler
import threading
import json
from datetime import datetime


class AnalyticsPage:
    """Advanced Video Analytics Dashboard"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.analyzer = VideoAnalyzer()
        self.analysis_results = {}
        self.create_ui()
    
    def create_ui(self):
        """Tạo giao diện analytics chuyên nghiệp"""
        # SCROLLABLE container
        scroll_container = ScrollableContainer(self.parent, settings=self.settings)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        container = scroll_container.get_frame()
        container.configure(bg=self.settings.BG_COLOR)
        
        # Padding frame
        content = tk.Frame(container, bg=self.settings.BG_COLOR)
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Header
        header_card = Card(content, title="📊 Bảng Điều Khiển Phân Tích TikTok", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="🎵 Chỉ Hỗ Trợ TikTok • Phân Tích Chuyên Nghiệp • Theo Dõi Hiệu Suất • Dự Báo Tăng Trưởng",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Phần nhập liệu
        input_card = Card(content, title="🎵 Nhập Link TikTok Để Phân Tích", settings=self.settings)
        input_card.pack(fill=tk.X, pady=(0, 10))
        
        input_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        input_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            input_frame,
            text="Link TikTok:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.url_entry = tk.Entry(
            input_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            relief=tk.SOLID,
            bd=2
        )
        self.url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=5)
        
        # Add placeholder text
        self.url_entry.insert(0, "https://www.tiktok.com/@username/video/...")
        self.url_entry.config(fg=self.settings.TEXT_MUTED)
        
        # Bind events for placeholder
        def on_focus_in(event):
            if self.url_entry.get() == "https://www.tiktok.com/@username/video/...":
                self.url_entry.delete(0, tk.END)
                self.url_entry.config(fg=self.settings.FG_COLOR)
        
        def on_focus_out(event):
            if not self.url_entry.get():
                self.url_entry.insert(0, "https://www.tiktok.com/@username/video/...")
                self.url_entry.config(fg=self.settings.TEXT_MUTED)
        
        self.url_entry.bind("<FocusIn>", on_focus_in)
        self.url_entry.bind("<FocusOut>", on_focus_out)
        
        self.analyze_btn = RoundedButton(
            input_frame,
            text="🔍 Phân Tích TikTok",
            command=self.start_analysis,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        )
        self.analyze_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # Trạng thái
        self.status_label = tk.Label(
            input_card,
            text="⏸️ Sẵn sàng phân tích",
            font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.status_label.pack(pady=(0, 15))
        
        # Results Container
        self.results_container = tk.Frame(content, bg=self.settings.BG_COLOR)
        self.results_container.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        # Create placeholder
        self.create_placeholder()
    
    def create_placeholder(self):
        """Tạo placeholder khi chưa có analysis"""
        placeholder_card = Card(self.results_container, title="🚀 Bắt Đầu Phân Tích", settings=self.settings)
        placeholder_card.pack(fill=tk.BOTH, expand=True)
        
        placeholder_content = tk.Frame(placeholder_card, bg=self.settings.CARD_BG)
        placeholder_content.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Icon
        tk.Label(
            placeholder_content,
            text="📈",
            font=(self.settings.FONT_EMOJI, 60),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(pady=(0, 20))
        
        # Tiêu đề
        tk.Label(
            placeholder_content,
            text="Phân Tích Video Chuyên Nghiệp",
            font=(self.settings.FONT_FAMILY, 18, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(pady=(0, 10))
        
        # Tính năng
        tinh_nang = [
            "🎯 Chấm Điểm Hiệu Suất (Theo Chuẩn VidIQ)",
            "🔍 Phân Tích & Tối Ưu SEO",
            "💬 Phân Tích Mô Hình Tương Tác", 
            "🔥 Theo Dõi Xu Hướng Tương Quan",
            "🏆 So Sánh Với Đối Thủ Cạnh Tranh",
            "🚀 Dự Báo Tiềm Năng Tăng Trưởng"
        ]
        
        for tinh_nang_item in tinh_nang:
            tk.Label(
                placeholder_content,
                text=tinh_nang_item,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED,
                anchor="w"
            ).pack(fill=tk.X, pady=2)
        
        # URL mẫu
        tk.Label(
            placeholder_content,
            text="\n💡 Thử với URL mẫu:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(pady=(20, 5))
        
        sample_btn = RoundedButton(
            placeholder_content,
            text="📱 Phân Tích Video TikTok Mẫu",
            command=self.analyze_sample,
            bg=self.settings.SUCCESS_COLOR,
            settings=self.settings
        )
        sample_btn.pack(pady=10)
    
    def validate_tiktok_url(self, url):
        """Kiểm tra URL TikTok hợp lệ"""
        import re
        
        # Các pattern TikTok URL hợp lệ
        tiktok_patterns = [
            r'https?://(?:www\.)?tiktok\.com/@[\w\.-]+/video/\d+',
            r'https?://(?:vm|vt)\.tiktok\.com/[\w\d]+',
            r'https?://(?:www\.)?tiktok\.com/t/[\w\d]+',
            r'https?://(?:www\.)?tiktok\.com/@[\w\.-]+/video/\d+\?.*',
            r'https?://(?:m\.)?tiktok\.com/@[\w\.-]+/video/\d+'
        ]
        
        # Kiểm tra nếu URL khớp với pattern TikTok
        for pattern in tiktok_patterns:
            if re.match(pattern, url):
                return True, ""
        
        # Kiểm tra nếu có chứa từ khóa TikTok nhưng format sai
        if 'tiktok.com' in url.lower():
            return False, "URL TikTok không đúng định dạng. Vui lòng sử dụng link video TikTok hợp lệ."
        
        return False, "Chỉ hỗ trợ phân tích video TikTok. Vui lòng nhập link TikTok hợp lệ."
    
    def start_analysis(self):
        """Bắt đầu phân tích video"""
        url = self.url_entry.get().strip()
        
        # Kiểm tra nếu là placeholder text hoặc rỗng
        if not url or url == "https://www.tiktok.com/@username/video/...":
            messagebox.showwarning("⚠️ Thiếu Link TikTok", 
                                 "Vui lòng nhập link video TikTok hợp lệ!\n\n" +
                                 "Ví dụ: https://www.tiktok.com/@username/video/1234567890")
            return
        
        # Validate TikTok URL
        is_valid, error_message = self.validate_tiktok_url(url)
        if not is_valid:
            messagebox.showerror("❌ URL Không Hợp Lệ", 
                               f"{error_message}\n\n" +
                               "✅ Format hợp lệ:\n" +
                               "• https://www.tiktok.com/@username/video/1234567890\n" +
                               "• https://vm.tiktok.com/ABC123\n" +
                               "• https://www.tiktok.com/t/ABC123")
            return
        
        self.analyze_btn.config(state=tk.DISABLED, text="🔄 Đang phân tích...")
        self.status_label.config(
            text="🔄 Đang phân tích TikTok...",
            fg=self.settings.WARNING_COLOR
        )
        
        # Clear previous results
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        # Show scraping status
        self.status_label.config(
            text="🔍 Đang scrape dữ liệu thật từ TikTok...",
            fg=self.settings.WARNING_COLOR
        )
        
        # Start analysis
        def callback(result):
            # Update status based on data source
            data_source = result.get('metadata', {}).get('data_source', 'unknown')
            if data_source == 'tiktok_scraper':
                status_text = "✅ Đã scrape thành công dữ liệu thật!"
                status_color = self.settings.SUCCESS_COLOR
            elif data_source == 'fallback_data':
                status_text = "⚠️ Sử dụng dữ liệu dự phòng (scraping thất bại)"
                status_color = self.settings.WARNING_COLOR
            else:
                status_text = "📊 Phân tích hoàn tất"
                status_color = self.settings.SUCCESS_COLOR
            
            self.status_label.config(text=status_text, fg=status_color)
            self.root.after(0, self.display_results, result)
        
        self.analyzer.analyze_video(url, callback)
    
    def analyze_sample(self):
        """Analyze sample video"""
        sample_url = "https://www.tiktok.com/@huynhhan_h/video/7554753957130702088"
        
        # Clear placeholder và nhập URL mẫu
        self.url_entry.config(fg=self.settings.FG_COLOR)
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, sample_url)
        self.start_analysis()
    
    def display_results(self, result):
        """Hiển thị kết quả phân tích"""
        self.analyze_btn.config(state=tk.NORMAL, text="🔍 Phân Tích TikTok")
        
        if not result.get('success'):
            self.status_label.config(
                text="❌ Phân tích thất bại",
                fg=self.settings.ERROR_COLOR
            )
            messagebox.showerror("Lỗi", f"Phân tích thất bại: {result.get('error', 'Lỗi không xác định')}")
            self.create_placeholder()
            return
        
        self.status_label.config(
            text="✅ Phân tích hoàn tất!",
            fg=self.settings.SUCCESS_COLOR
        )
        
        self.analysis_results = result
        
        # Create results layout
        self.create_results_ui(result)
    
    def create_results_ui(self, result):
        """Tạo UI hiển thị kết quả hoàn chỉnh"""
        # Overall Score Card
        self.create_overall_score_card(result)
        
        # Performance Metrics (Enhanced)
        self.create_performance_card(result)
        
        # Advanced Metrics Card
        self.create_advanced_metrics_card(result)
        
        # Audience Demographics Card  
        if result.get('audience_analysis'):
            self.create_audience_demographics_card(result)
        
        # SEO Analysis (Enhanced)
        self.create_seo_card(result)
        
        # Content Optimization Card  
        self.create_content_optimization_card(result)
        
        # Engagement Analysis
        self.create_engagement_card(result)
        
        # Competitor Analysis
        self.create_competitor_card(result)
        
        # Growth Potential
        self.create_growth_card(result)
        
        # NEW: Advanced Features Cards
        if result.get('competitor_analysis'):
            self.create_advanced_competitor_card(result)
            
        if result.get('trend_analysis'):
            self.create_trend_analysis_card(result)
            
        if result.get('advanced_seo_analysis'):
            self.create_advanced_seo_card(result)
        
        # NEW: Detailed Data Display Cards
        self.create_detailed_metadata_card(result)
        
        # Data Source Info Card
        self.create_data_source_card(result)
        
        # Enhanced Recommendations
        self.create_recommendations_card(result)
    
    def create_overall_score_card(self, result):
        """Hiển thị điểm tổng thể theo style VidIQ"""
        overall = result.get('overall_score', {})
        
        score_card = Card(self.results_container, title="🏆 Điểm Hiệu Suất Tổng Thể", settings=self.settings)
        score_card.pack(fill=tk.X, pady=(0, 10))
        
        score_frame = tk.Frame(score_card, bg=self.settings.CARD_BG)
        score_frame.pack(pady=15)
        
        # Main score circle
        score_display = tk.Frame(score_frame, bg=self.settings.CARD_BG)
        score_display.pack(side=tk.LEFT, padx=20)
        
        score = overall.get('score', 0)
        grade = overall.get('grade', 'D')
        
        # Score color
        if score >= 80:
            score_color = self.settings.SUCCESS_COLOR
        elif score >= 60:
            score_color = self.settings.WARNING_COLOR
        else:
            score_color = self.settings.ERROR_COLOR
        
        tk.Label(
            score_display,
            text=f"{score}",
            font=(self.settings.FONT_FAMILY, 36, "bold"),
            bg=self.settings.CARD_BG,
            fg=score_color
        ).pack()
        
        tk.Label(
            score_display,
            text=f"Xếp loại: {grade}",
            font=(self.settings.FONT_FAMILY, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack()
        
        # Breakdown
        breakdown_frame = tk.Frame(score_frame, bg=self.settings.CARD_BG)
        breakdown_frame.pack(side=tk.LEFT, padx=20, fill=tk.Y)
        
        breakdown = overall.get('breakdown', {})
        weights = overall.get('weights', {})
        
        for metric, score_val in breakdown.items():
            weight = weights.get(metric, 0)
            
            metric_frame = tk.Frame(breakdown_frame, bg=self.settings.CARD_BG)
            metric_frame.pack(fill=tk.X, pady=2)
            
            # Dịch tên metric sang tiếng Việt
            metric_viet = {
                'performance': 'Hiệu suất',
                'seo': 'SEO',
                'engagement': 'Tương tác',
                'growth': 'Tăng trưởng'
            }.get(metric, metric.title())
            
            tk.Label(
                metric_frame,
                text=f"{metric_viet}:",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                width=15,
                anchor="w"
            ).pack(side=tk.LEFT)
            
            tk.Label(
                metric_frame,
                text=f"{score_val:.1f} ({weight*100:.0f}%)",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED
            ).pack(side=tk.LEFT)
    
    def create_performance_card(self, result):
        """Performance metrics card"""
        performance = result.get('performance', {})
        
        perf_card = Card(self.results_container, title="📈 Hiệu Suất Chi Tiết", settings=self.settings)
        perf_card.pack(fill=tk.X, pady=(0, 10))
        
        perf_content = tk.Frame(perf_card, bg=self.settings.CARD_BG)
        perf_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Performance tier
        tier = performance.get('tier', 'poor')
        tier_colors = {
            'excellent': self.settings.SUCCESS_COLOR,
            'good': self.settings.ACCENT_COLOR,
            'average': self.settings.WARNING_COLOR,
            'poor': self.settings.ERROR_COLOR
        }
        
        tier_frame = tk.Frame(perf_content, bg=self.settings.CARD_BG)
        tier_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            tier_frame,
            text=f"Mức Hiệu Suất: {tier.upper()}",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=tier_colors.get(tier, self.settings.FG_COLOR)
        ).pack(side=tk.LEFT)
        
        tk.Label(
            tier_frame,
            text=f"Tiềm Năng Viral: {performance.get('viral_potential', 0)}%",
            font=(self.settings.FONT_FAMILY, 12),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.RIGHT)
        
        # Metrics grid
        metrics_frame = tk.Frame(perf_content, bg=self.settings.CARD_BG)
        metrics_frame.pack(fill=tk.X)
        
        metrics = performance.get('metrics', {})
        rates = {
            'Lượt Xem': f"{metrics.get('views', 0):,}",
            'Lượt Thích': f"{metrics.get('likes', 0):,}",
            'Chia Sẻ': f"{metrics.get('shares', 0):,}",
            'Bình Luận': f"{metrics.get('comments', 0):,}",
            'Tỷ Lệ Tương Tác': f"{performance.get('engagement_rate', 0):.2f}%",
            'Tốc Độ Tăng Trưởng': performance.get('growth_velocity', 'chậm').title()
        }
        
        row = 0
        col = 0
        for label, value in rates.items():
            metric_frame = tk.Frame(metrics_frame, bg=self.settings.CARD_BG)
            metric_frame.grid(row=row, column=col, padx=10, pady=5, sticky="w")
            
            tk.Label(
                metric_frame,
                text=f"{label}:",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED
            ).pack(anchor="w")
            
            tk.Label(
                metric_frame,
                text=value,
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            col += 1
            if col >= 3:
                col = 0
                row += 1
    
    def create_seo_card(self, result):
        """SEO Analysis card"""
        seo = result.get('seo_score', {})
        
        seo_card = Card(self.results_container, title="🔍 Phân Tích SEO", settings=self.settings)
        seo_card.pack(fill=tk.X, pady=(0, 10))
        
        seo_content = tk.Frame(seo_card, bg=self.settings.CARD_BG)
        seo_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Overall SEO score
        overall_seo = seo.get('overall_score', 0)
        tk.Label(
            seo_content,
            text=f"Điểm SEO: {overall_seo}/100",
            font=(self.settings.FONT_FAMILY, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        # SEO breakdown
        title_info = seo.get('title', {})
        hashtag_info = seo.get('hashtags', {})
        
        breakdown_frame = tk.Frame(seo_content, bg=self.settings.CARD_BG)
        breakdown_frame.pack(fill=tk.X)
        
        # Title analysis
        title_frame = tk.Frame(breakdown_frame, bg=self.settings.CARD_BG)
        title_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            title_frame,
            text=f"Điểm Tiêu Đề: {title_info.get('score', 0)}/50",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        tk.Label(
            title_frame,
            text=f"Độ Dài: {title_info.get('length', 0)} ký tự",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.RIGHT)
        
        # Hashtag analysis
        hashtag_frame = tk.Frame(breakdown_frame, bg=self.settings.CARD_BG)
        hashtag_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            hashtag_frame,
            text=f"Điểm Hashtag: {hashtag_info.get('score', 0)}/45",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        tk.Label(
            hashtag_frame,
            text=f"Số Lượng: {hashtag_info.get('count', 0)} | Trending: {hashtag_info.get('trending_count', 0)}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.RIGHT)
    
    def create_engagement_card(self, result):
        """Engagement analysis card"""
        engagement = result.get('engagement', {})
        
        eng_card = Card(self.results_container, title="💬 Phân Tích Tương Tác", settings=self.settings)
        eng_card.pack(fill=tk.X, pady=(0, 10))
        
        eng_content = tk.Frame(eng_card, bg=self.settings.CARD_BG)
        eng_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Quality and score
        quality = engagement.get('quality', 'poor')
        score = engagement.get('score', 0)
        
        quality_colors = {
            'excellent': self.settings.SUCCESS_COLOR,
            'good': self.settings.ACCENT_COLOR,
            'average': self.settings.WARNING_COLOR,
            'poor': self.settings.ERROR_COLOR
        }
        
        header_frame = tk.Frame(eng_content, bg=self.settings.CARD_BG)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            header_frame,
            text=f"Chất Lượng Tương Tác: {quality.upper()}",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=quality_colors.get(quality, self.settings.FG_COLOR)
        ).pack(side=tk.LEFT)
        
        tk.Label(
            header_frame,
            text=f"Điểm: {score}/100",
            font=(self.settings.FONT_FAMILY, 12),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(side=tk.RIGHT)
        
        # Engagement ratios
        ratios = engagement.get('ratios', {})
        ratios_frame = tk.Frame(eng_content, bg=self.settings.CARD_BG)
        ratios_frame.pack(fill=tk.X)
        
        ratio_labels = {
            'like_to_view': 'Tỷ Lệ Thích',
            'comment_to_like': 'Tỷ Lệ Bình Luận/Thích',
            'share_to_view': 'Tỷ Lệ Chia Sẻ',
            'save_to_view': 'Tỷ Lệ Lưu'
        }
        
        for key, label in ratio_labels.items():
            ratio_frame = tk.Frame(ratios_frame, bg=self.settings.CARD_BG)
            ratio_frame.pack(fill=tk.X, pady=2)
            
            tk.Label(
                ratio_frame,
                text=f"{label}:",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                width=20,
                anchor="w"
            ).pack(side=tk.LEFT)
            
            value = ratios.get(key, 0)
            tk.Label(
                ratio_frame,
                text=f"{value:.2f}%",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.ACCENT_COLOR
            ).pack(side=tk.LEFT)
    
    def create_competitor_card(self, result):
        """Competitor analysis card"""
        competitor = result.get('competitor_data', {})
        
        comp_card = Card(self.results_container, title="🏆 Phân Tích Đối Thủ", settings=self.settings)
        comp_card.pack(fill=tk.X, pady=(0, 10))
        
        comp_content = tk.Frame(comp_card, bg=self.settings.CARD_BG)
        comp_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Market position
        position = competitor.get('market_position', 'follower')
        ranking = competitor.get('ranking', 0)
        total = competitor.get('total_compared', 0)
        
        position_colors = {
            'leader': self.settings.SUCCESS_COLOR,
            'competitive': self.settings.ACCENT_COLOR,
            'follower': self.settings.WARNING_COLOR
        }
        
        tk.Label(
            comp_content,
            text=f"Vị Trí Thị Trường: {position.upper()} (Hạng {ranking}/{total})",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=position_colors.get(position, self.settings.FG_COLOR)
        ).pack(anchor="w", pady=(0, 10))
        
        # Performance vs average
        vs_avg = competitor.get('performance_vs_average', 0)
        category_avg = competitor.get('category_average', 0)
        
        tk.Label(
            comp_content,
            text=f"So Với Trung Bình Danh Mục: {vs_avg:+.1f}%",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.SUCCESS_COLOR if vs_avg > 0 else self.settings.ERROR_COLOR
        ).pack(anchor="w", pady=2)
        
        tk.Label(
            comp_content,
            text=f"Lượt Xem Trung Bình Danh Mục: {category_avg:,}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(anchor="w", pady=2)
    
    def create_growth_card(self, result):
        """Growth potential card"""
        growth = result.get('growth_potential', {})
        
        growth_card = Card(self.results_container, title="🚀 Tiềm Năng Tăng Trưởng", settings=self.settings)
        growth_card.pack(fill=tk.X, pady=(0, 10))
        
        growth_content = tk.Frame(growth_card, bg=self.settings.CARD_BG)
        growth_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Growth score and potential
        score = growth.get('score', 0)
        potential = growth.get('potential', 'low')
        
        potential_colors = {
            'high': self.settings.SUCCESS_COLOR,
            'medium': self.settings.WARNING_COLOR,
            'low': self.settings.ERROR_COLOR
        }
        
        tk.Label(
            growth_content,
            text=f"Tiềm Năng Tăng Trưởng: {potential.upper()} ({score:.1f}/100)",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=potential_colors.get(potential, self.settings.FG_COLOR)
        ).pack(anchor="w", pady=(0, 10))
        
        # Projected growth
        projections = growth.get('projected_growth', {})
        if projections:
            tk.Label(
                growth_content,
                text="📈 Dự Báo Lượt Xem:",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            for period, views in projections.items():
                tk.Label(
                    growth_content,
                    text=f"  {period}: {views:,} lượt xem",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w", pady=1)
    
    def create_recommendations_card(self, result):
        """Recommendations card"""
        recommendations = result.get('recommendations', [])
        
        rec_card = Card(self.results_container, title="💡 Khuyến Nghị Tối Ưu", settings=self.settings)
        rec_card.pack(fill=tk.X, pady=(0, 10))
        
        rec_content = tk.Frame(rec_card, bg=self.settings.CARD_BG)
        rec_content.pack(fill=tk.X, padx=20, pady=15)
        
        if recommendations:
            for i, rec in enumerate(recommendations, 1):
                rec_frame = tk.Frame(rec_content, bg=self.settings.CARD_BG)
                rec_frame.pack(fill=tk.X, pady=3)
                
                tk.Label(
                    rec_frame,
                    text=f"{i}. {rec}",
                    font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.FG_COLOR,
                    anchor="w",
                    justify=tk.LEFT
                ).pack(fill=tk.X)
        else:
            tk.Label(
                rec_content,
                text="🎉 Tuyệt vời! Video của bạn đã được tối ưu tốt.",
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.SUCCESS_COLOR
            ).pack()
    
    def create_advanced_metrics_card(self, result):
        """Card hiển thị advanced metrics"""
        advanced_metrics = result.get('advanced_metrics', {})
        
        metrics_card = Card(self.results_container, title="⚡ Phân Tích Nâng Cao", settings=self.settings)
        metrics_card.pack(fill=tk.X, pady=(0, 10))
        
        metrics_content = tk.Frame(metrics_card, bg=self.settings.CARD_BG)
        metrics_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Watch Time Metrics
        watch_metrics = advanced_metrics.get('watch_time_metrics', {})
        
        watch_frame = tk.Frame(metrics_content, bg=self.settings.CARD_BG)
        watch_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            watch_frame,
            text="⏱️ Thời Gian Xem",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w")
        
        completion_rate = watch_metrics.get('completion_rate', 0)
        avg_watch_time = watch_metrics.get('average_watch_time_seconds', 0)
        
        tk.Label(
            watch_frame,
            text=f"Tỷ lệ xem hết: {completion_rate:.1f}% | Thời gian xem TB: {avg_watch_time:.1f}s",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(anchor="w")
        
        # Click Metrics
        click_metrics = advanced_metrics.get('click_metrics', {})
        
        click_frame = tk.Frame(metrics_content, bg=self.settings.CARD_BG)
        click_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            click_frame,
            text="🖱️ Hiệu Suất Click",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w")
        
        ctr = click_metrics.get('click_through_rate', 0)
        thumbnail_eff = click_metrics.get('thumbnail_effectiveness', 'medium')
        
        ctr_color = self.settings.SUCCESS_COLOR if ctr > 8 else \
                   self.settings.WARNING_COLOR if ctr > 5 else self.settings.ERROR_COLOR
        
        tk.Label(
            click_frame,
            text=f"CTR: {ctr:.2f}% | Thumbnail: {thumbnail_eff.upper()}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=ctr_color
        ).pack(anchor="w")
        
        # Engagement Velocity
        velocity_metrics = advanced_metrics.get('engagement_velocity', {})
        
        velocity_frame = tk.Frame(metrics_content, bg=self.settings.CARD_BG)
        velocity_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            velocity_frame,
            text="🚀 Tốc Độ Engagement",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w")
        
        velocity_type = velocity_metrics.get('velocity_type', 'slow')
        velocity_score = velocity_metrics.get('velocity_score', 0)
        time_to_peak = velocity_metrics.get('time_to_peak', 'N/A')
        
        velocity_colors = {
            'viral': self.settings.SUCCESS_COLOR,
            'fast': self.settings.ACCENT_COLOR, 
            'steady': self.settings.WARNING_COLOR,
            'slow': self.settings.ERROR_COLOR
        }
        
        tk.Label(
            velocity_frame,
            text=f"Tốc độ: {velocity_type.upper()} ({velocity_score}/100) | Đỉnh sau: {time_to_peak}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=velocity_colors.get(velocity_type, self.settings.FG_COLOR)
        ).pack(anchor="w")
    
    def create_audience_demographics_card(self, result):
        """Card hiển thị audience demographics"""
        audience_analysis = result.get('audience_analysis', {})
        demographics = audience_analysis.get('audience_stats', {})
        
        demo_card = Card(self.results_container, title="👥 Phân Tích Đối Tượng", settings=self.settings)
        demo_card.pack(fill=tk.X, pady=(0, 10))
        
        demo_content = tk.Frame(demo_card, bg=self.settings.CARD_BG)
        demo_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Age Groups
        age_groups = demographics.get('age_groups', {})
        if age_groups:
            age_frame = tk.Frame(demo_content, bg=self.settings.CARD_BG)
            age_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                age_frame,
                text="👶 Nhóm Tuổi:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            # Show top 3 age groups
            sorted_ages = sorted(age_groups.items(), 
                               key=lambda x: x[1]['percentage'], reverse=True)[:3]
            
            for age_range, data in sorted_ages:
                percentage = data['percentage']
                tk.Label(
                    age_frame,
                    text=f"  {age_range}: {percentage}%",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w")
        
        # Top Locations
        locations = demographics.get('locations', {})
        if locations:
            location_frame = tk.Frame(demo_content, bg=self.settings.CARD_BG)
            location_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                location_frame,
                text="📍 Địa Điểm:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            # Show top 3 locations
            sorted_locations = sorted(locations.items(), key=lambda x: x[1], reverse=True)[:3]
            
            for location, percentage in sorted_locations:
                tk.Label(
                    location_frame,
                    text=f"  {location}: {percentage}%",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w")
        
        # Devices
        devices = demographics.get('devices', {})
        if devices:
            device_frame = tk.Frame(demo_content, bg=self.settings.CARD_BG)
            device_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                device_frame,
                text="📱 Thiết Bị:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            for device, percentage in devices.items():
                tk.Label(
                    device_frame,
                    text=f"  {device}: {percentage}%",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w")
        
        # Audience Quality
        audience_quality = audience_analysis.get('audience_quality', {})
        quality_tier = audience_quality.get('quality_tier', 'trung bình')
        real_users = audience_quality.get('real_users_percentage', 0)
        
        quality_frame = tk.Frame(demo_content, bg=self.settings.CARD_BG)
        quality_frame.pack(fill=tk.X)
        
        tk.Label(
            quality_frame,
            text=f"✅ Chất Lượng: {quality_tier.upper()} ({real_users}% người dùng thật)",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.SUCCESS_COLOR if quality_tier == 'excellent' else 
               self.settings.WARNING_COLOR if quality_tier == 'good' else self.settings.ERROR_COLOR
        ).pack(anchor="w")
    
    def create_content_optimization_card(self, result):
        """Card hiển thị content optimization"""
        content_opt = result.get('content_optimization', {})
        
        opt_card = Card(self.results_container, title="🎯 Tối Ưu Nội Dung", settings=self.settings)
        opt_card.pack(fill=tk.X, pady=(0, 10))
        
        opt_content = tk.Frame(opt_card, bg=self.settings.CARD_BG)
        opt_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Overall Optimization Score
        overall_opt = content_opt.get('toi_uu_tong_the', {})
        opt_score = overall_opt.get('overall_score', 0)
        opt_grade = overall_opt.get('grade', 'C')
        
        score_frame = tk.Frame(opt_content, bg=self.settings.CARD_BG)
        score_frame.pack(fill=tk.X, pady=(0, 10))
        
        score_color = self.settings.SUCCESS_COLOR if opt_score >= 80 else \
                     self.settings.WARNING_COLOR if opt_score >= 60 else self.settings.ERROR_COLOR
        
        tk.Label(
            score_frame,
            text=f"🎯 Điểm Tối Ưu: {opt_score:.1f}/100 (Grade {opt_grade})",
            font=(self.settings.FONT_FAMILY, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=score_color
        ).pack(anchor="w")
        
        # Title Optimization
        title_opt = content_opt.get('toi_uu_tieu_de', {})
        title_variations = title_opt.get('title_variations', [])
        
        if title_variations:
            title_frame = tk.Frame(opt_content, bg=self.settings.CARD_BG)
            title_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                title_frame,
                text="📝 Đề Xuất Title Tốt Nhất:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            best_title = max(title_variations, key=lambda x: x.get('predicted_ctr', 0)) if title_variations else {'title': 'N/A', 'predicted_ctr': 0}
            
            tk.Label(
                title_frame,
                text=f"  \"{best_title.get('title', 'N/A')}\"",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.ACCENT_COLOR,
                wraplength=400
            ).pack(anchor="w", fill=tk.X)
            
            tk.Label(
                title_frame,
                text=f"  Dự đoán CTR: {best_title.get('predicted_ctr', 0)}% | Views: {best_title.get('predicted_views', 0):,}",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED
            ).pack(anchor="w")
        
        # Timing Optimization
        timing_opt = content_opt.get('toi_uu_thoi_gian', {})
        timing_recs = timing_opt.get('recommendations', [])
        
        if timing_recs:
            timing_frame = tk.Frame(opt_content, bg=self.settings.CARD_BG)
            timing_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                timing_frame,
                text="⏰ Thời Gian Đăng Tối Ưu:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            for rec in timing_recs[:2]:
                tk.Label(
                    timing_frame,
                    text=f"  • {rec}",
                    font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED,
                    wraplength=400
                ).pack(anchor="w", fill=tk.X)
        
        # Priority Actions
        priority_actions = content_opt.get('hanh_dong_uu_tien', [])
        
        if priority_actions:
            priority_frame = tk.Frame(opt_content, bg=self.settings.CARD_BG)
            priority_frame.pack(fill=tk.X)
            
            tk.Label(
                priority_frame,
                text="🚨 Hành Động Ưu Tiên:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.ERROR_COLOR
            ).pack(anchor="w")
            
            for action in priority_actions[:2]:
                priority_color = self.settings.ERROR_COLOR if action.get('priority') == 'High' else self.settings.WARNING_COLOR
                
                tk.Label(
                    priority_frame,
                    text=f"  🔥 {action.get('action', 'N/A')} (Impact: +{action.get('potential_impact', 0)})",
                    font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=priority_color,
                    wraplength=400
                ).pack(anchor="w", fill=tk.X)
    
    def create_advanced_competitor_card(self, result):
        """Card phân tích đối thủ nâng cao"""
        competitor_analysis = result.get('competitor_analysis', {})
        
        comp_card = Card(self.results_container, title="🎯 Phân Tích Đối Thủ Nâng Cao", settings=self.settings)
        comp_card.pack(fill=tk.X, pady=(0, 10))
        
        comp_content = tk.Frame(comp_card, bg=self.settings.CARD_BG)
        comp_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Market position
        market_position = competitor_analysis.get('market_position', {})
        position = market_position.get('market_position', 'Follower')
        
        tk.Label(
            comp_content,
            text=f"🏆 Vị Trí Thị Trường: {position}",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.SUCCESS_COLOR if position == 'Leader' else self.settings.WARNING_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        # Top competitors
        competitors = competitor_analysis.get('competitor_profiles', [])[:3]
        if competitors:
            tk.Label(
                comp_content,
                text="📊 Top Đối Thủ:",
                font=(self.settings.FONT_FAMILY, 11, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            for comp in competitors:
                comp_frame = tk.Frame(comp_content, bg=self.settings.CARD_BG)
                comp_frame.pack(fill=tk.X, pady=2)
                
                tk.Label(
                    comp_frame,
                    text=f"  {comp['username']}: {comp['avg_views']:,} views/video",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w")
    
    def create_trend_analysis_card(self, result):
        """Card phân tích xu hướng"""
        trend_analysis = result.get('trend_analysis', {})
        
        trend_card = Card(self.results_container, title="📈 Phân Tích Xu Hướng Viral", settings=self.settings)
        trend_card.pack(fill=tk.X, pady=(0, 10))
        
        trend_content = tk.Frame(trend_card, bg=self.settings.CARD_BG)
        trend_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Viral prediction
        viral_prediction = trend_analysis.get('viral_prediction', {})
        viral_score = viral_prediction.get('viral_score', 0)
        viral_category = viral_prediction.get('viral_category', 'Low')
        
        tk.Label(
            trend_content,
            text=f"🔥 Tiềm Năng Viral: {viral_category} ({viral_score}/100)",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.SUCCESS_COLOR if viral_score > 70 else self.settings.WARNING_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        # Current trends
        current_trends = trend_analysis.get('current_trends', [])[:3]
        if current_trends:
            tk.Label(
                trend_content,
                text="🚀 Xu Hướng Hot:",
                font=(self.settings.FONT_FAMILY, 11, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            for trend in current_trends:
                trend_frame = tk.Frame(trend_content, bg=self.settings.CARD_BG)
                trend_frame.pack(fill=tk.X, pady=2)
                
                tk.Label(
                    trend_frame,
                    text=f"  📊 {trend['topic']}: +{trend['growth_rate']:.1f}%",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.ACCENT_COLOR
                ).pack(anchor="w")
    
    def create_advanced_seo_card(self, result):
        """Card SEO nâng cao"""
        seo_analysis = result.get('advanced_seo_analysis', {})
        
        seo_card = Card(self.results_container, title="🔍 SEO Nâng Cao & Tối Ưu", settings=self.settings)
        seo_card.pack(fill=tk.X, pady=(0, 10))
        
        seo_content = tk.Frame(seo_card, bg=self.settings.CARD_BG)
        seo_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Overall SEO score
        overall_seo = seo_analysis.get('overall_seo_score', {})
        seo_score = overall_seo.get('overall_score', 0)
        seo_grade = overall_seo.get('grade', 'C')
        
        tk.Label(
            seo_content,
            text=f"🎯 Điểm SEO: {seo_score}/100 (Grade {seo_grade})",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.SUCCESS_COLOR if seo_score > 75 else self.settings.WARNING_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        # Component scores
        component_scores = overall_seo.get('component_scores', {})
        
        components_frame = tk.Frame(seo_content, bg=self.settings.CARD_BG)
        components_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            components_frame,
            text="📋 Chi Tiết Thành Phần:",
            font=(self.settings.FONT_FAMILY, 11, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 5))
        
        component_labels = {
            'title': 'Tiêu đề',
            'hashtags': 'Hashtags', 
            'keywords': 'Từ khóa',
            'description': 'Mô tả'
        }
        
        for component, score in component_scores.items():
            comp_frame = tk.Frame(components_frame, bg=self.settings.CARD_BG)
            comp_frame.pack(fill=tk.X, pady=1)
            
            label = component_labels.get(component, component.title())
            color = self.settings.SUCCESS_COLOR if score > 75 else self.settings.WARNING_COLOR if score > 50 else self.settings.ERROR_COLOR
            
            tk.Label(
                comp_frame,
                text=f"  {label}: {score:.1f}/100",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                bg=self.settings.CARD_BG,
                fg=color
            ).pack(anchor="w")
        
        # Search visibility prediction
        search_visibility = seo_analysis.get('search_visibility', {})
        visibility_score = search_visibility.get('visibility_score', 0)
        
        tk.Label(
            seo_content,
            text=f"👁️ Khả Năng Hiển Thị: {visibility_score:.1f}% - {search_visibility.get('ranking_prediction', 'N/A')}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(anchor="w")
    
    def create_data_source_card(self, result):
        """Card hiển thị thông tin nguồn dữ liệu"""
        metadata = result.get('metadata', {})
        data_source = metadata.get('data_source', 'unknown')
        
        # Chỉ hiển thị nếu có thông tin scraping
        if data_source not in ['tiktok_scraper', 'fallback_data', 'fallback_mock']:
            return
        
        source_card = Card(self.results_container, title="📡 Thông Tin Nguồn Dữ Liệu", settings=self.settings)
        source_card.pack(fill=tk.X, pady=(0, 10))
        
        source_content = tk.Frame(source_card, bg=self.settings.CARD_BG)
        source_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Data source status
        if data_source == 'tiktok_scraper':
            status_icon = "✅"
            status_text = "Dữ liệu thật từ TikTok"
            status_color = self.settings.SUCCESS_COLOR
            detail_text = f"Scrape thành công lúc {metadata.get('scraped_at', 'N/A')}"
        elif data_source == 'fallback_data':
            status_icon = "⚠️"
            status_text = "Dữ liệu dự phòng"
            status_color = self.settings.WARNING_COLOR
            scraping_error = metadata.get('scraping_error', 'Unknown error')
            detail_text = f"Lỗi scraping: {scraping_error}"
        else:
            status_icon = "🔄"
            status_text = "Dữ liệu mô phỏng"
            status_color = self.settings.TEXT_MUTED
            detail_text = "Sử dụng dữ liệu mô phỏng cho demo"
        
        tk.Label(
            source_content,
            text=f"{status_icon} {status_text}",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=status_color
        ).pack(anchor="w", pady=(0, 5))
        
        tk.Label(
            source_content,
            text=detail_text,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        ).pack(anchor="w")
        
        # Real data metrics if available
        if data_source == 'tiktok_scraper':
            metrics_frame = tk.Frame(source_content, bg=self.settings.CARD_BG)
            metrics_frame.pack(fill=tk.X, pady=(10, 0))
            
            tk.Label(
                metrics_frame,
                text="📊 Dữ liệu thật được scrape:",
                font=(self.settings.FONT_FAMILY, 11, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            # Show key metrics
            real_metrics = [
                f"👀 Views: {metadata.get('views', 0):,}",
                f"❤️ Likes: {metadata.get('likes', 0):,}",
                f"💬 Comments: {metadata.get('comments', 0):,}",
                f"📤 Shares: {metadata.get('shares', 0):,}"
            ]
            
            for metric in real_metrics:
                tk.Label(
                    metrics_frame,
                    text=f"  {metric}",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.ACCENT_COLOR
                ).pack(anchor="w")
    
    def create_detailed_metadata_card(self, result):
        """Card hiển thị metadata chi tiết"""
        metadata = result.get('metadata', {})
        
        metadata_card = Card(self.results_container, title="📋 Thông Tin Video Chi Tiết", settings=self.settings)
        metadata_card.pack(fill=tk.X, pady=(0, 10))
        
        metadata_content = tk.Frame(metadata_card, bg=self.settings.CARD_BG)
        metadata_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Video info section
        video_frame = tk.Frame(metadata_content, bg=self.settings.CARD_BG)
        video_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            video_frame,
            text="🎬 Thông Tin Video",
            font=(self.settings.FONT_FAMILY, 12, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w")
        
        # Video details
        video_details = [
            ("Tiêu đề", metadata.get('title', 'N/A')),
            ("Tác giả", f"@{metadata.get('creator', 'N/A')}"),
            ("Thời lượng", f"{metadata.get('duration', 0)}s"),
            ("Ngôn ngữ", metadata.get('language', 'N/A')),
            ("Danh mục", metadata.get('category', 'N/A')),
            ("Hashtags", ', '.join(metadata.get('hashtags', [])) if metadata.get('hashtags') else 'Không có')
        ]
        
        for label, value in video_details:
            detail_frame = tk.Frame(video_frame, bg=self.settings.CARD_BG)
            detail_frame.pack(fill=tk.X, pady=1)
            
            tk.Label(
                detail_frame,
                text=f"{label}:",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED,
                width=12,
                anchor="w"
            ).pack(side=tk.LEFT)
            
            tk.Label(
                detail_frame,
                text=str(value)[:100] + ("..." if len(str(value)) > 100 else ""),
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                anchor="w",
                wraplength=400
            ).pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Creator info section if available
        creator_info = metadata.get('creator_info', {})
        if creator_info:
            creator_frame = tk.Frame(metadata_content, bg=self.settings.CARD_BG)
            creator_frame.pack(fill=tk.X, pady=(10, 0))
            
            tk.Label(
                creator_frame,
                text="👤 Thông Tin Tác Giả",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            creator_stats = [
                ("Người theo dõi", f"{creator_info.get('followers', 0):,}"),
                ("Đang theo dõi", f"{creator_info.get('following', 0):,}"),
                ("Tổng video", f"{creator_info.get('videos', 0):,}"),
                ("Tên hiển thị", creator_info.get('nickname', 'N/A'))
            ]
            
            creator_grid = tk.Frame(creator_frame, bg=self.settings.CARD_BG)
            creator_grid.pack(fill=tk.X)
            
            for i, (label, value) in enumerate(creator_stats):
                stat_frame = tk.Frame(creator_grid, bg=self.settings.CARD_BG)
                stat_frame.grid(row=i//2, column=i%2, padx=10, pady=2, sticky="w")
                
                tk.Label(
                    stat_frame,
                    text=f"{label}:",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w")
                
                tk.Label(
                    stat_frame,
                    text=value,
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.ACCENT_COLOR
                ).pack(anchor="w")
    
    def create_audience_demographics_card(self, result):
        """Card hiển thị phân tích audience chi tiết"""
        audience = result.get('audience_analysis', {})
        
        audience_card = Card(self.results_container, title="👥 Phân Tích Đối Tượng Xem", settings=self.settings)
        audience_card.pack(fill=tk.X, pady=(0, 10))
        
        audience_content = tk.Frame(audience_card, bg=self.settings.CARD_BG)
        audience_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Summary section
        summary = audience.get('summary', {})
        if summary:
            summary_frame = tk.Frame(audience_content, bg=self.settings.CARD_BG)
            summary_frame.pack(fill=tk.X, pady=(0, 15))
            
            tk.Label(
                summary_frame,
                text=f"📊 Tổng Quan: {summary.get('overall_rating', 'N/A')}",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.SUCCESS_COLOR
            ).pack(anchor="w")
            
            tk.Label(
                summary_frame,
                text=f"🎯 Điểm mạnh: {summary.get('key_strength', 'N/A')}",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                wraplength=500
            ).pack(anchor="w", pady=2)
        
        # Insights section
        insights = audience.get('insights', [])
        if insights:
            insights_frame = tk.Frame(audience_content, bg=self.settings.CARD_BG)
            insights_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(
                insights_frame,
                text="💡 Thông Tin Chi Tiết",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            for insight in insights[:5]:  # Show top 5 insights
                tk.Label(
                    insights_frame,
                    text=f"  • {insight}",
                    font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED,
                    anchor="w",
                    wraplength=500
                ).pack(fill=tk.X, pady=1)
        
        # Performance analysis
        performance = audience.get('performance_analysis', {})
        if performance:
            perf_frame = tk.Frame(audience_content, bg=self.settings.CARD_BG)
            perf_frame.pack(fill=tk.X, pady=(10, 0))
            
            tk.Label(
                perf_frame,
                text="📈 Phân Tích Hiệu Suất",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            perf_data = [
                ("Mức hiệu suất", performance.get('performance_level', 'N/A')),
                ("Điểm viral", f"{performance.get('viral_score', 0):.1f}/100"),
                ("Tiềm năng tăng trưởng", performance.get('growth_potential', 'N/A'))
            ]
            
            for label, value in perf_data:
                tk.Label(
                    perf_frame,
                    text=f"  {label}: {value}",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED
                ).pack(anchor="w", pady=1)
    
    def create_content_optimization_card(self, result):
        """Card hiển thị tối ưu nội dung chi tiết"""
        content_opt = result.get('content_optimization', {})
        
        opt_card = Card(self.results_container, title="✨ Tối Ưu Hóa Nội Dung", settings=self.settings)
        opt_card.pack(fill=tk.X, pady=(0, 10))
        
        opt_content = tk.Frame(opt_card, bg=self.settings.CARD_BG)
        opt_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Optimization score - safe conversion
        try:
            opt_score = float(content_opt.get('optimization_score', 0))
        except (ValueError, TypeError):
            opt_score = 0
            
        score_color = self.settings.SUCCESS_COLOR if opt_score > 80 else \
                     self.settings.WARNING_COLOR if opt_score > 60 else self.settings.ERROR_COLOR
        
        tk.Label(
            opt_content,
            text=f"🎯 Điểm Tối Ưu: {opt_score:.1f}/100",
            font=(self.settings.FONT_FAMILY, 14, "bold"),
            bg=self.settings.CARD_BG,
            fg=score_color
        ).pack(anchor="w", pady=(0, 10))
        
        # Performance level
        perf_level = content_opt.get('performance_level', 'N/A')
        tk.Label(
            opt_content,
            text=f"📊 Mức hiệu suất: {perf_level}",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 10))
        
        # Suggestions
        suggestions = content_opt.get('suggestions', [])
        if suggestions:
            tk.Label(
                opt_content,
                text="💡 Đề Xuất Cải Thiện",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            for suggestion in suggestions[:5]:
                tk.Label(
                    opt_content,
                    text=f"  • {suggestion}",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.TEXT_MUTED,
                    anchor="w",
                    wraplength=500
                ).pack(fill=tk.X, pady=1)
        
        # Timing analysis
        timing = content_opt.get('timing_analysis', {})
        if timing and timing.get('optimal_times'):
            timing_frame = tk.Frame(opt_content, bg=self.settings.CARD_BG)
            timing_frame.pack(fill=tk.X, pady=(10, 0))
            
            tk.Label(
                timing_frame,
                text="⏰ Thời Gian Tối Ưu",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w")
            
            optimal_times = timing.get('optimal_times', [])
            times_text = ', '.join(optimal_times) if optimal_times else 'Chưa xác định'
            
            tk.Label(
                timing_frame,
                text=f"  Khung giờ đăng tốt nhất: {times_text}",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.ACCENT_COLOR
            ).pack(anchor="w")

    def create_advanced_competitor_card(self, result):
        """Card hiển thị phân tích đối thủ nâng cao"""
        comp_analysis = result.get('competitor_analysis', {})
        
        comp_card = Card(self.results_container, title="🏆 Phân Tích Đối Thủ Nâng Cao", settings=self.settings)
        comp_card.pack(fill=tk.X, pady=(0, 10))
        
        comp_content = tk.Frame(comp_card, bg=self.settings.CARD_BG)
        comp_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Current performance
        current_perf = comp_analysis.get('current_performance', {})
        if current_perf:
            tk.Label(
                comp_content,
                text=f"🎯 Tier cạnh tranh: {current_perf.get('competitive_tier', 'N/A').upper()}",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.SUCCESS_COLOR
            ).pack(anchor="w", pady=(0, 5))
            
            strengths = current_perf.get('strength_indicators', [])[:3]
            if strengths:
                tk.Label(
                    comp_content,
                    text="💪 Điểm mạnh:",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.FG_COLOR
                ).pack(anchor="w", pady=(5, 0))
                
                for strength in strengths:
                    tk.Label(
                        comp_content,
                        text=f"  • {strength}",
                        font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                        bg=self.settings.CARD_BG,
                        fg=self.settings.TEXT_MUTED
                    ).pack(anchor="w")
        
        # Competitive score
        comp_score = comp_analysis.get('competitive_score', {})
        if comp_score:
            score = comp_score.get('competitive_score', 0)
            rating = comp_score.get('competitive_rating', 'N/A')
            
            score_color = self.settings.SUCCESS_COLOR if score > 80 else \
                         self.settings.WARNING_COLOR if score > 60 else self.settings.ERROR_COLOR
            
            tk.Label(
                comp_content,
                text=f"📊 Điểm cạnh tranh: {score}/100 ({rating})",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=score_color
            ).pack(anchor="w", pady=(10, 0))
    
    def create_trend_analysis_card(self, result):
        """Card hiển thị phân tích xu hướng"""
        trend_analysis = result.get('trend_analysis', {})
        
        trend_card = Card(self.results_container, title="📈 Phân Tích Xu Hướng", settings=self.settings)
        trend_card.pack(fill=tk.X, pady=(0, 10))
        
        trend_content = tk.Frame(trend_card, bg=self.settings.CARD_BG)
        trend_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Viral prediction
        viral_pred = trend_analysis.get('viral_prediction', {})
        if viral_pred:
            # Safe conversion for viral score
            try:
                viral_score = float(viral_pred.get('viral_score', 0))
            except (ValueError, TypeError):
                viral_score = 0
                
            viral_category = viral_pred.get('viral_category', 'N/A')
            viral_prob = viral_pred.get('viral_probability', 0)
            
            viral_color = self.settings.SUCCESS_COLOR if viral_score > 70 else \
                         self.settings.WARNING_COLOR if viral_score > 50 else self.settings.ERROR_COLOR
            
            tk.Label(
                trend_content,
                text=f"🔥 Điểm viral: {viral_score}/100 ({viral_category})",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=viral_color
            ).pack(anchor="w")
            
            # Safe format for viral probability
            try:
                viral_prob_text = f"{float(viral_prob):.1f}%" if viral_prob else "N/A"
            except (ValueError, TypeError):
                viral_prob_text = str(viral_prob) if viral_prob else "N/A"
            
            tk.Label(
                trend_content,
                text=f"📊 Xác suất viral: {viral_prob_text}",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED
            ).pack(anchor="w", pady=(0, 10))
        
        # Hashtag trends
        hashtag_trends = trend_analysis.get('hashtag_trends', {})
        if hashtag_trends:
            effectiveness = hashtag_trends.get('hashtag_effectiveness', 'N/A')
            
            tk.Label(
                trend_content,
                text=f"#️⃣ Hiệu quả hashtag: {effectiveness.upper()}",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(0, 5))
        
        # Trend recommendations
        trend_recs = trend_analysis.get('trend_recommendations', [])
        if trend_recs:
            tk.Label(
                trend_content,
                text="💡 Khuyến nghị xu hướng:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(10, 5))
            
            for rec in trend_recs[:3]:
                if isinstance(rec, dict):
                    rec_type = rec.get('type', 'N/A')
                    rec_text = rec.get('recommendation', 'N/A')
                    urgency = rec.get('urgency', 'Medium')
                    
                    urgency_color = self.settings.ERROR_COLOR if urgency == 'High' else \
                                   self.settings.WARNING_COLOR if urgency == 'Medium' else self.settings.SUCCESS_COLOR
                    
                    tk.Label(
                        trend_content,
                        text=f"  🎯 {rec_type}: {rec_text} ({urgency})",
                        font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                        bg=self.settings.CARD_BG,
                        fg=urgency_color,
                        wraplength=500
                    ).pack(fill=tk.X, pady=1)
    
    def create_advanced_seo_card(self, result):
        """Card hiển thị phân tích SEO nâng cao"""
        seo_analysis = result.get('advanced_seo_analysis', {})
        
        seo_card = Card(self.results_container, title="🔍 Phân Tích SEO Nâng Cao", settings=self.settings)
        seo_card.pack(fill=tk.X, pady=(0, 10))
        
        seo_content = tk.Frame(seo_card, bg=self.settings.CARD_BG)
        seo_content.pack(fill=tk.X, padx=20, pady=15)
        
        # Overall SEO score
        overall_seo = seo_analysis.get('overall_seo_score', {})
        if overall_seo:
            # Safe conversion for score
            try:
                score = float(overall_seo.get('overall_score', 0))
            except (ValueError, TypeError):
                score = 0
                
            grade = overall_seo.get('grade', 'N/A')
            
            score_color = self.settings.SUCCESS_COLOR if score > 80 else \
                         self.settings.WARNING_COLOR if score > 60 else self.settings.ERROR_COLOR
            
            tk.Label(
                seo_content,
                text=f"🎯 Điểm SEO tổng: {score}/100 (Xếp hạng {grade})",
                font=(self.settings.FONT_FAMILY, 14, "bold"),
                bg=self.settings.CARD_BG,
                fg=score_color
            ).pack(anchor="w", pady=(0, 10))
        
        # Component scores
        components = [
            ('title_seo', 'Tiêu đề SEO'),
            ('description_seo', 'Mô tả SEO'), 
            ('hashtag_seo', 'Hashtag SEO'),
            ('keyword_optimization', 'Tối ưu từ khóa')
        ]
        
        for component_key, component_name in components:
            component_data = seo_analysis.get(component_key, {})
            if component_data:
                score_key = f"{component_key.split('_')[0]}_score"
                component_score = component_data.get(score_key, 0)
                
                tk.Label(
                    seo_content,
                    text=f"  {component_name}: {component_score}/100",
                    font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
                    bg=self.settings.CARD_BG,
                    fg=self.settings.FG_COLOR
                ).pack(anchor="w", pady=1)
        
        # Search visibility
        search_visibility = seo_analysis.get('search_visibility', {})
        if search_visibility:
            # Safe conversion for visibility metrics
            try:
                visibility_score = float(search_visibility.get('visibility_score', 0))
            except (ValueError, TypeError):
                visibility_score = 0
                
            try:
                discovery_chance = float(search_visibility.get('discovery_chance', 0))
            except (ValueError, TypeError):
                discovery_chance = 0
            
            tk.Label(
                seo_content,
                text=f"🔍 Khả năng hiển thị: {visibility_score:.0f}/100 | Cơ hội khám phá: {discovery_chance:.1f}%",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.ACCENT_COLOR
            ).pack(anchor="w", pady=(10, 5))
        
        # SEO recommendations
        seo_recs = seo_analysis.get('seo_recommendations', [])
        if seo_recs:
            tk.Label(
                seo_content,
                text="💡 Khuyến nghị SEO:",
                font=(self.settings.FONT_FAMILY, 12, "bold"),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR
            ).pack(anchor="w", pady=(10, 5))
            
            for rec in seo_recs[:3]:
                if isinstance(rec, dict):
                    category = rec.get('category', 'N/A')
                    action = rec.get('action', 'N/A')
                    priority = rec.get('priority', 'Medium')
                    impact = rec.get('estimated_impact', 'N/A')
                    
                    priority_color = self.settings.ERROR_COLOR if priority == 'High' else \
                                    self.settings.WARNING_COLOR if priority == 'Medium' else self.settings.SUCCESS_COLOR
                    
                    tk.Label(
                        seo_content,
                        text=f"  🎯 {category}: {action}",
                        font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                        bg=self.settings.CARD_BG,
                        fg=priority_color,
                        wraplength=500
                    ).pack(fill=tk.X, pady=1)
                    
                    tk.Label(
                        seo_content,
                        text=f"     Tác động dự kiến: {impact}",
                        font=(self.settings.FONT_FAMILY, 9),
                        bg=self.settings.CARD_BG,
                        fg=self.settings.TEXT_MUTED
                    ).pack(anchor="w")

    @property
    def root(self):
        """Get root window"""
        widget = self.parent
        while widget.master:
            widget = widget.master
        return widget
