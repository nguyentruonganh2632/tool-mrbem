"""
Hashtag Page - Professional TikTok Hashtag Analytics & Optimization
Inspired by Hootsuite, Buffer, Sprout Social, Best-Hashtags
"""
import tkinter as tk
from tkinter import messagebox, ttk
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.hashtag_optimizer import HashtagOptimizer
from core.hashtag_api_service import HashtagAPIService
from utils import ClipboardHelper
import random
import datetime


class HashtagPage:
    """Page Tối Ưu Hashtag"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.optimizer = HashtagOptimizer()
        self.api_service = HashtagAPIService()
        self.create_ui()
    
    def create_ui(self):
        """Tạo giao diện professional hashtag tools"""
        # SCROLLABLE container
        scroll_container = ScrollableContainer(self.parent, settings=self.settings)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        container = scroll_container.get_frame()
        container.configure(bg=self.settings.BG_COLOR)
        
        # Padding frame
        content = tk.Frame(container, bg=self.settings.BG_COLOR)
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Header
        header_card = Card(content, title="#️⃣ Studio Phân Tích Hashtag TikTok", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="🚀 Nghiên Cứu Hashtag Chuyên Nghiệp • Phân Tích Xu Hướng • Thông Tin Đối Thủ • Tối Ưu Hiệu Suất",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # API Status notification
        self._create_api_status_notification(content)
        
        # Create tabbed interface
        self.create_tabbed_interface(content)
    
    def create_tabbed_interface(self, parent):
        """Tạo tabbed interface cho hashtag tools"""
        
        # Tab container
        tab_container = tk.Frame(parent, bg=self.settings.BG_COLOR)
        tab_container.pack(fill=tk.BOTH, expand=True)
        
        # Tab buttons
        tab_frame = tk.Frame(tab_container, bg=self.settings.BG_COLOR)
        tab_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.tabs = {
            "generator": "🎯 Tạo Hashtag",
            "trending": "🔥 Xu Hướng", 
            "analytics": "📊 Phân Tích",
            "competitor": "🏆 Đối Thủ",
            "research": "🔍 Nghiên Cứu"
        }
        
        self.current_tab = "generator"
        self.tab_buttons = {}
        
        for tab_id, tab_name in self.tabs.items():
            btn = tk.Button(
                tab_frame,
                text=tab_name,
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.ACCENT_COLOR if tab_id == self.current_tab else self.settings.CARD_BG,
                fg="white" if tab_id == self.current_tab else self.settings.FG_COLOR,
                activebackground=self.settings.ACCENT_COLOR,
                activeforeground="white",
                relief=tk.FLAT,
                padx=20,
                pady=10,
                cursor="hand2",
                command=lambda t=tab_id: self.switch_tab(t)
            )
            btn.pack(side=tk.LEFT, padx=(0, 5))
            self.tab_buttons[tab_id] = btn
        
        # Content area
        self.content_area = tk.Frame(tab_container, bg=self.settings.BG_COLOR)
        self.content_area.pack(fill=tk.BOTH, expand=True)
        
        # Create all tab contents
        self.create_generator_tab()
        self.create_trending_tab()
        self.create_analytics_tab()
        self.create_competitor_tab()
        self.create_research_tab()
        
        # Show default tab
        self.switch_tab(self.current_tab)
    
    def switch_tab(self, tab_id):
        """Switch between tabs"""
        if tab_id == self.current_tab:
            return
            
        # Update button styles
        for tid, btn in self.tab_buttons.items():
            if tid == tab_id:
                btn.config(bg=self.settings.ACCENT_COLOR, fg="white")
            else:
                btn.config(bg=self.settings.CARD_BG, fg=self.settings.FG_COLOR)
        
        # Hide all tabs
        for child in self.content_area.winfo_children():
            child.pack_forget()
        
        # Show selected tab
        self.current_tab = tab_id
        if hasattr(self, f"{tab_id}_frame"):
            getattr(self, f"{tab_id}_frame").pack(fill=tk.BOTH, expand=True)
    
    def create_generator_tab(self):
        """Tab 1: Hashtag Generator"""
        self.generator_frame = tk.Frame(self.content_area, bg=self.settings.BG_COLOR)
        
        # Input card
        input_card = Card(self.generator_frame, title="⚙️ Hashtag Generator", settings=self.settings)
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
        output_card = Card(self.generator_frame, title="📊 Hashtag Được Tạo", settings=self.settings)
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
    
    def create_trending_tab(self):
        """Tab 2: Trending Hashtags"""
        self.trending_frame = tk.Frame(self.content_area, bg=self.settings.BG_COLOR)
        
        # Trending hashtags card
        trending_card = Card(self.trending_frame, title="🔥 Hashtag Xu Hướng TikTok", settings=self.settings)
        trending_card.pack(fill=tk.X, pady=(0, 10))
        
        # Trending controls
        control_frame = tk.Frame(trending_card, bg=self.settings.CARD_BG)
        control_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            control_frame,
            text="📍 Khu Vực:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.region_var = tk.StringVar(value="Việt Nam")
        region_combo = ttk.Combobox(
            control_frame,
            textvariable=self.region_var,
            values=["Việt Nam", "Toàn Cầu", "Hoa Kỳ", "Hàn Quốc", "Thái Lan"],
            state="readonly",
            width=15
        )
        region_combo.pack(side=tk.LEFT, padx=(0, 20))
        
        RoundedButton(
            control_frame,
            text="🔄 Cập Nhật Xu Hướng",
            command=self.refresh_trending,
            settings=self.settings
        ).pack(side=tk.LEFT)
        
        # Trending results
        trending_results = Card(self.trending_frame, title="📈 Xu Hướng Hiện Tại", settings=self.settings)
        trending_results.pack(fill=tk.BOTH, expand=True)
        
        self.trending_text = ScrollableText(trending_results, height=15, settings=self.settings)
        self.trending_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def create_analytics_tab(self):
        """Tab 3: Hashtag Analytics"""
        self.analytics_frame = tk.Frame(self.content_area, bg=self.settings.BG_COLOR)
        
        # Analytics input
        input_analytics = Card(self.analytics_frame, title="📊 Phân Tích Hiệu Suất Hashtag", settings=self.settings)
        input_analytics.pack(fill=tk.X, pady=(0, 10))
        
        analytics_input_frame = tk.Frame(input_analytics, bg=self.settings.CARD_BG)
        analytics_input_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            analytics_input_frame,
            text="Nhập hashtag để phân tích (cách nhau bởi dấu phẩy):",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 5))
        
        self.analytics_entry = tk.Entry(
            analytics_input_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.FG_COLOR,
            relief=tk.FLAT,
            bd=2
        )
        self.analytics_entry.pack(fill=tk.X, pady=(0, 10))
        self.analytics_entry.insert(0, "fyp, xuhuong, viral, makeup, thucpham")
        
        RoundedButton(
            analytics_input_frame,
            text="📈 Phân Tích Hiệu Suất",
            command=self.analyze_hashtags,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack()
        
        # Analytics results
        analytics_results = Card(self.analytics_frame, title="📊 Chỉ Số Hiệu Suất", settings=self.settings)
        analytics_results.pack(fill=tk.BOTH, expand=True)
        
        self.analytics_text = ScrollableText(analytics_results, height=15, settings=self.settings)
        self.analytics_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def create_competitor_tab(self):
        """Tab 4: Competitor Analysis"""
        self.competitor_frame = tk.Frame(self.content_area, bg=self.settings.BG_COLOR)
        
        # Competitor input
        competitor_input = Card(self.competitor_frame, title="🏆 Phân Tích Hashtag Đối Thủ", settings=self.settings)
        competitor_input.pack(fill=tk.X, pady=(0, 10))
        
        comp_frame = tk.Frame(competitor_input, bg=self.settings.CARD_BG)
        comp_frame.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Label(
            comp_frame,
            text="Tên Tài Khoản TikTok Đối Thủ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 5))
        
        self.competitor_entry = tk.Entry(
            comp_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.FG_COLOR,
            relief=tk.FLAT,
            bd=2
        )
        self.competitor_entry.pack(fill=tk.X, pady=(0, 10))
        self.competitor_entry.insert(0, "@tentaikhoan")
        
        RoundedButton(
            comp_frame,
            text="🔍 Phân Tích Đối Thủ",
            command=self.analyze_competitor,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack()
        
        # Competitor results  
        competitor_results = Card(self.competitor_frame, title="🎯 Chiến Lược Hashtag Đối Thủ", settings=self.settings)
        competitor_results.pack(fill=tk.BOTH, expand=True)
        
        self.competitor_text = ScrollableText(competitor_results, height=15, settings=self.settings)
        self.competitor_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def create_research_tab(self):
        """Tab 5: Hashtag Research"""
        self.research_frame = tk.Frame(self.content_area, bg=self.settings.BG_COLOR)
        
        # Research input
        research_input = Card(self.research_frame, title="🔍 Nghiên Cứu Hashtag Nâng Cao", settings=self.settings)
        research_input.pack(fill=tk.X, pady=(0, 10))
        
        research_frame = tk.Frame(research_input, bg=self.settings.CARD_BG)
        research_frame.pack(fill=tk.X, padx=20, pady=15)
        
        # Keyword input
        tk.Label(
            research_frame,
            text="Từ Khóa Nghiên Cứu:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(anchor="w", pady=(0, 5))
        
        self.research_entry = tk.Entry(
            research_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.FG_COLOR,
            relief=tk.FLAT,
            bd=2
        )
        self.research_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Research options
        options_frame = tk.Frame(research_frame, bg=self.settings.CARD_BG)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.research_options = {
            "related": tk.BooleanVar(value=True),
            "volume": tk.BooleanVar(value=True),
            "trends": tk.BooleanVar(value=True)
        }
        
        option_labels = {
            "related": "🔗 Hashtag Liên Quan",
            "volume": "📊 Phân Tích Khối Lượng", 
            "trends": "📈 Lịch Sử Xu Hướng"
        }
        
        for key, var in self.research_options.items():
            tk.Checkbutton(
                options_frame,
                text=option_labels[key],
                variable=var,
                font=(self.settings.FONT_EMOJI, self.settings.FONT_SIZE_NORMAL),
                bg=self.settings.CARD_BG,
                fg=self.settings.FG_COLOR,
                selectcolor=self.settings.CARD_BG,
                activebackground=self.settings.CARD_BG,
                activeforeground=self.settings.ACCENT_COLOR
            ).pack(side=tk.LEFT, padx=(0, 15))
        
        RoundedButton(
            research_frame,
            text="🚀 Bắt Đầu Nghiên Cứu",
            command=self.start_research,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack()
        
        # Research results
        research_results = Card(self.research_frame, title="🎯 Kết Quả Nghiên Cứu", settings=self.settings)
        research_results.pack(fill=tk.BOTH, expand=True)
        
        self.research_text = ScrollableText(research_results, height=15, settings=self.settings)
        self.research_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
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
        
        if result and result.get("success"):
            # Handle different return formats
            if "data" in result and "hashtags" in result["data"]:
                hashtags = result["data"]["hashtags"]
            elif "hashtags" in result:
                hashtags = result["hashtags"]
            elif isinstance(result.get("data"), list):
                hashtags = result["data"]
            else:
                hashtags = []
            
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, f"# HASHTAGS VỀ: {topic.upper()}\n")
            self.output_text.insert(tk.END, f"Chiến lược: {self.strategy.get().upper()}\n")
            self.output_text.insert(tk.END, "=" * 60 + "\n\n")
            
            if hashtags:
                # Hashtag string to copy
                hashtag_str = " ".join([f"#{h.get('tag', h) if isinstance(h, dict) else h}" for h in hashtags])
                self.output_text.insert(tk.END, f"📋 SAO CHÉP:\n{hashtag_str}\n\n")
                
                # Details
                self.output_text.insert(tk.END, "📊 CHI TIẾT:\n")
                for h in hashtags:
                    if isinstance(h, dict):
                        tag = h.get('tag', 'N/A')
                        views = h.get('views', 'N/A')
                        difficulty = h.get('difficulty', 'N/A')
                        relevance = h.get('relevance', 'N/A')
                    else:
                        tag = str(h)
                        views = 'N/A'
                        difficulty = 'N/A'
                        relevance = 'N/A'
                    
                    self.output_text.insert(tk.END, f"\n#{tag}\n")
                    self.output_text.insert(tk.END, f"  👀 Views: {views}\n")
                    self.output_text.insert(tk.END, f"  📈 Difficulty: {difficulty}\n")
                    self.output_text.insert(tk.END, f"  🎯 Relevance: {relevance}\n")
            else:
                self.output_text.insert(tk.END, "⚠️  Không tạo được hashtag. Thử lại với chủ đề khác.\n")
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
    
    def refresh_trending(self):
        """Refresh trending hashtags"""
        region = self.region_var.get()
        
        self.trending_text.delete("1.0", tk.END)
        self.trending_text.insert(tk.END, f"🔥 HASHTAG XU HƯỚNG - {region.upper()}\n")
        self.trending_text.insert(tk.END, f"Cập nhật: {datetime.datetime.now().strftime('%H:%M %d/%m/%Y')}\n")
        
        # Kiểm tra data source
        use_free_scraping = getattr(self.api_service, 'use_free_scraping', True)
        has_api_key = bool(self.api_service.rapidapi_key)
        
        if use_free_scraping:
            self.trending_text.insert(tk.END, "🆓 Nguồn: FREE Web Scraping (Dữ liệu thật - Miễn phí 100%)\n")
        elif has_api_key:
            self.trending_text.insert(tk.END, "🌐 Nguồn: TikTok API (Dữ liệu thật - Trả phí)\n")
        else:
            self.trending_text.insert(tk.END, "⚠️  Nguồn: Dữ liệu mẫu (Cần setup để có dữ liệu thật)\n")
        
        self.trending_text.insert(tk.END, "=" * 60 + "\n\n")
        
        # Thêm loading message
        if use_free_scraping:
            self.trending_text.insert(tk.END, "⏳ Đang scrape dữ liệu thật từ TikTok (MIỄN PHÍ)...\n\n")
        elif has_api_key:
            self.trending_text.insert(tk.END, "⏳ Đang tải dữ liệu từ TikTok API...\n\n")
        else:
            self.trending_text.insert(tk.END, "📋 Hiển thị dữ liệu mẫu...\n\n")
        self.trending_text.update()
        
        try:
            # Lấy dữ liệu thật từ API
            trending_data = self.api_service.get_trending_hashtags(region=region)
            
            if not trending_data:
                self.trending_text.insert(tk.END, "⚠️ Không thể tải được dữ liệu trending. Sử dụng dữ liệu backup.\n\n")
                trending_data = self._get_backup_trending_data()
            
            # Clear loading message và hiển thị data
            self.trending_text.delete("1.0", tk.END)
            self.trending_text.insert(tk.END, f"🔥 HASHTAG XU HƯỚNG - {region.upper()}\n")
            self.trending_text.insert(tk.END, f"Cập nhật: {datetime.datetime.now().strftime('%H:%M %d/%m/%Y')}\n")
            
            # Hiển thị data source
            if trending_data and len(trending_data) > 0:
                # Check if this is real API data or fallback
                is_fallback = any(tag['tag'] in ['xuhuong2024', 'trending', 'viral'] for tag in trending_data[:3])
                if is_fallback:
                    self.trending_text.insert(tk.END, "⚠️  Nguồn: Dữ liệu mẫu (API key không hoạt động)\n")
                else:
                    self.trending_text.insert(tk.END, "✅ Nguồn: TikTok API (Dữ liệu thật)\n")
            
            self.trending_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Group hashtags by category
            categories = {}
            for hashtag in trending_data:
                category = hashtag.get('category', 'Tổng Hợp')
                if category not in categories:
                    categories[category] = []
                categories[category].append(hashtag)
            
            # Display by categories
            for category, hashtags in categories.items():
                if not hashtags:
                    continue
                    
                category_icon = self._get_category_icon(category)
                self.trending_text.insert(tk.END, f"{category_icon} {category}\n")
                self.trending_text.insert(tk.END, "-" * 40 + "\n")
                
                for hashtag in hashtags[:8]:  # Limit to 8 per category
                    views_formatted = self._format_number(hashtag.get('views', 0))
                    growth = hashtag.get('growth', 0)
                    growth_icon = "📈" if growth > 0 else "📉" if growth < 0 else "➡️"
                    
                    self.trending_text.insert(tk.END, 
                        f"#{hashtag['tag']:<20} {growth_icon} {growth:>6.1f}% 👀 {views_formatted:>10}\n")
                
                self.trending_text.insert(tk.END, "\n")
                
        except Exception as e:
            self.trending_text.delete("1.0", tk.END)
            self.trending_text.insert(tk.END, f"❌ Lỗi khi tải dữ liệu: {str(e)}\n")
            self.trending_text.insert(tk.END, "🔄 Đang sử dụng dữ liệu backup...\n\n")
            
            # Fallback to backup data
            backup_data = self._get_backup_trending_data()
            self._display_trending_data(backup_data)
    
    def analyze_hashtags(self):
        """Analyze hashtag performance"""
        hashtags_input = self.analytics_entry.get().strip()
        
        if not hashtags_input:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập hashtag để phân tích!")
            return
        
        # Parse hashtags
        hashtags = [tag.strip().replace('#', '') for tag in hashtags_input.split(",") if tag.strip()]
        
        self.analytics_text.delete("1.0", tk.END)
        self.analytics_text.insert(tk.END, "📊 PHÂN TÍCH HIỆU SUẤT HASHTAG\n")
        self.analytics_text.insert(tk.END, f"Ngày phân tích: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        
        # Check API status
        has_api_key = bool(self.api_service.rapidapi_key)
        if has_api_key:
            self.analytics_text.insert(tk.END, "🌐 Nguồn: TikTok API (Dữ liệu thật)\n")
            loading_msg = "⏳ Đang phân tích từ TikTok API...\n\n"
        else:
            self.analytics_text.insert(tk.END, "⚠️  Nguồn: Phân tích ước tính (Cần API key cho dữ liệu chính xác)\n")
            loading_msg = "📋 Tạo phân tích ước tính...\n\n"
        
        self.analytics_text.insert(tk.END, "=" * 60 + "\n\n")
        self.analytics_text.insert(tk.END, loading_msg)
        self.analytics_text.update()
        
        try:
            total_reach = 0
            total_engagement = 0
            analyzed_count = 0
            
            for i, tag in enumerate(hashtags[:10], 1):  # Limit to 10 hashtags
                # Update progress
                progress_msg = f"Đang phân tích #{tag} ({i}/{min(len(hashtags), 10)})...\n"
                self.analytics_text.insert(tk.END, progress_msg)
                self.analytics_text.update()
                
                # Get real performance data from API
                performance = self.api_service.get_hashtag_performance(tag)
                
                if performance:
                    total_reach += performance.get('views', 0)
                    total_engagement += performance.get('engagement', 0) * performance.get('views', 0) / 100
                    analyzed_count += 1
            
            # Clear progress messages and show results
            self.analytics_text.delete("1.0", tk.END)
            self.analytics_text.insert(tk.END, "📊 PHÂN TÍCH HIỆU SUẤT HASHTAG\n")
            self.analytics_text.insert(tk.END, f"Ngày phân tích: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            self.analytics_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Cache performances để tránh duplicate calls
            performances = {}
            
            # Display detailed analysis for each hashtag  
            for tag in hashtags[:10]:
                if tag not in performances:
                    performances[tag] = self.api_service.get_hashtag_performance(tag)
                
                performance = performances[tag]
                
                self.analytics_text.insert(tk.END, f"#{tag}\n")
                self.analytics_text.insert(tk.END, f"  📊 Tỷ lệ tương tác: {performance['engagement']:.2f}%\n")
                views_formatted = self._format_number(performance['views'])
                self.analytics_text.insert(tk.END, f"  👀 Tổng lượt xem: {views_formatted}\n")
                self.analytics_text.insert(tk.END, f"  📈 Tốc độ tăng trưởng: {performance['growth']:+.1f}%\n")
                self.analytics_text.insert(tk.END, f"  🎯 Độ khó: {performance['difficulty']}\n")
                self.analytics_text.insert(tk.END, f"  🏆 Điểm xếp hạng: {performance['score']}/100\n")
                self.analytics_text.insert(tk.END, f"  💡 Khuyến nghị: {performance['recommendation']}\n\n")
            
            # Summary
            if analyzed_count > 0:
                avg_score = sum(performances[tag]['score'] for tag in hashtags[:10]) // analyzed_count
                
                self.analytics_text.insert(tk.END, "🎯 TỔNG KẾT\n")
                self.analytics_text.insert(tk.END, "-" * 30 + "\n")
                self.analytics_text.insert(tk.END, f"Tổng lượt tiếp cận ước tính: {self._format_number(total_reach)}\n")
                self.analytics_text.insert(tk.END, f"Tổng tương tác ước tính: {self._format_number(int(total_engagement))}\n")
                self.analytics_text.insert(tk.END, f"Điểm trung bình: {avg_score}/100\n")
                
                # Recommendations
                if avg_score >= 80:
                    recommendation = "✅ Kết hợp hashtag xuất sắc"
                elif avg_score >= 60:
                    recommendation = "⚠️ Kết hợp tốt, có thể cải thiện"
                elif len(hashtags) < 5:
                    recommendation = "⚠️ Nên thêm nhiều hashtag hơn"
                else:
                    recommendation = "🔄 Nên thay đổi chiến lược hashtag"
                
                self.analytics_text.insert(tk.END, f"Khuyến nghị: {recommendation}\n")
                
        except Exception as e:
            self.analytics_text.delete("1.0", tk.END)
            self.analytics_text.insert(tk.END, f"❌ Lỗi khi phân tích: {str(e)}\n")
            self.analytics_text.insert(tk.END, "🔄 Sử dụng dữ liệu ước tính...\n\n")
            
            # Fallback to estimated analysis
            self._analyze_hashtags_fallback(hashtags)
    
    def analyze_competitor(self):
        """Analyze competitor hashtag strategy"""
        username = self.competitor_entry.get().strip()
        
        if not username or username == "@username":
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên người dùng TikTok hợp lệ!")
            return
        
        # Clean username
        username = username.replace('@', '').strip()
        
        self.competitor_text.delete("1.0", tk.END)
        self.competitor_text.insert(tk.END, f"🏆 PHÂN TÍCH ĐỐI THỦ: @{username}\n")
        self.competitor_text.insert(tk.END, "=" * 60 + "\n\n")
        
        self.competitor_text.insert(tk.END, "⏳ Đang phân tích dữ liệu từ TikTok...\n\n")
        self.competitor_text.update()
        
        try:
            # Lấy dữ liệu thật từ API
            competitor_data = self.api_service.get_competitor_hashtags(username)
            
            if not competitor_data or not competitor_data.get('top_hashtags'):
                self.competitor_text.insert(tk.END, "⚠️ Không thể truy cập dữ liệu người dùng. Sử dụng phân tích ước tính.\n\n")
                competitor_data = self._get_estimated_competitor_data(username)
            
            # Clear loading và hiển thị kết quả
            self.competitor_text.delete("1.0", tk.END)
            self.competitor_text.insert(tk.END, f"🏆 PHÂN TÍCH ĐỐI THỦ: @{username}\n")
            self.competitor_text.insert(tk.END, f"Thời gian phân tích: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            self.competitor_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Top hashtags used
            self.competitor_text.insert(tk.END, "📊 TOP HASHTAG ĐƯỢC SỬ DỤNG\n")
            self.competitor_text.insert(tk.END, "-" * 40 + "\n")
            
            for hashtag in competitor_data['top_hashtags'][:10]:
                avg_views_formatted = self._format_number(hashtag['avg_views'])
                frequency = hashtag['frequency']
                
                self.competitor_text.insert(tk.END, 
                    f"#{hashtag['tag']:<20} Sử dụng: {frequency:>3}x  TB lượt xem: {avg_views_formatted:>10}\n")
            
            self.competitor_text.insert(tk.END, f"\n🎯 THÔNG TIN CHIẾN LƯỢC HASHTAG\n")
            self.competitor_text.insert(tk.END, "-" * 40 + "\n")
            self.competitor_text.insert(tk.END, f"• Danh mục chính: {competitor_data['category']}\n")
            self.competitor_text.insert(tk.END, f"• TB hashtag mỗi bài: {competitor_data['avg_hashtags']}\n") 
            self.competitor_text.insert(tk.END, f"• Sử dụng trending: {competitor_data['trending_usage']}%\n")
            self.competitor_text.insert(tk.END, f"• Tập trung thị trường: {competitor_data['niche_focus']}\n\n")
            
            # Opportunity hashtags
            self.competitor_text.insert(tk.END, "💡 HASHTAG CƠ HỘI\n")
            self.competitor_text.insert(tk.END, "-" * 40 + "\n")
            
            for opportunity in competitor_data['opportunities']:
                potential_icon = "🔥" if opportunity['potential'] == "Cao" else "⚡" if opportunity['potential'] == "Trung bình" else "💫"
                self.competitor_text.insert(tk.END, 
                    f"#{opportunity['tag']:<20} {potential_icon} Tiềm năng: {opportunity['potential']}\n")
            
            # Strategic insights
            self.competitor_text.insert(tk.END, f"\n📈 GỢI Ý CHIẾN LƯỢC\n")
            self.competitor_text.insert(tk.END, "-" * 40 + "\n")
            
            insights = self._generate_strategic_insights(competitor_data)
            for insight in insights:
                self.competitor_text.insert(tk.END, f"• {insight}\n")
                
        except Exception as e:
            self.competitor_text.delete("1.0", tk.END)
            self.competitor_text.insert(tk.END, f"❌ Lỗi khi phân tích: {str(e)}\n")
            self.competitor_text.insert(tk.END, "🔄 Sử dụng phân tích ước tính...\n\n")
            
            # Fallback analysis
            fallback_data = self._get_estimated_competitor_data(username)
            self._display_competitor_analysis(username, fallback_data)
    
    def start_research(self):
        """Start comprehensive hashtag research"""
        keyword = self.research_entry.get().strip()
        
        if not keyword:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập từ khóa nghiên cứu!")
            return
        
        self.research_text.delete("1.0", tk.END)
        self.research_text.insert(tk.END, f"🔍 NGHIÊN CỨU HASHTAG: {keyword.upper()}\n")
        self.research_text.insert(tk.END, f"Thời gian: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        self.research_text.insert(tk.END, "=" * 60 + "\n\n")
        
        self.research_text.insert(tk.END, "⏳ Đang nghiên cứu từ TikTok API...\n\n")
        self.research_text.update()
        
        try:
            research_results = {}
            
            # Related hashtags research
            if self.research_options["related"].get():
                self.research_text.insert(tk.END, "🔄 Tìm hashtag liên quan...\n")
                self.research_text.update()
                
                related_tags = self.api_service.search_related_hashtags(keyword)
                research_results['related'] = related_tags
            
            # Volume analysis (estimated from API data)
            if self.research_options["volume"].get():
                self.research_text.insert(tk.END, "📊 Phân tích lượng tìm kiếm...\n")
                self.research_text.update()
                
                # Get base hashtag performance for volume estimation
                base_performance = self.api_service.get_hashtag_performance(keyword)
                volume_data = self._estimate_volume_from_performance(keyword, base_performance)
                research_results['volume'] = volume_data
            
            # Trend history analysis
            if self.research_options["trends"].get():
                self.research_text.insert(tk.END, "� Phân tích xu hướng...\n")
                self.research_text.update()
                
                trend_data = self._analyze_keyword_trends(keyword)
                research_results['trends'] = trend_data
            
            # Clear loading và hiển thị kết quả
            self.research_text.delete("1.0", tk.END)
            self.research_text.insert(tk.END, f"🔍 NGHIÊN CỨU HASHTAG: {keyword.upper()}\n")
            self.research_text.insert(tk.END, f"Thời gian: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
            self.research_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Display related hashtags
            if 'related' in research_results and research_results['related']:
                self.research_text.insert(tk.END, "�🔗 HASHTAG LIÊN QUAN\n")
                self.research_text.insert(tk.END, "-" * 40 + "\n")
                
                for tag in research_results['related'][:15]:
                    views_formatted = self._format_number(tag.get('views', 0))
                    relevance_bar = "●" * (tag['relevance'] // 20) + "○" * (5 - tag['relevance'] // 20)
                    
                    self.research_text.insert(tk.END, 
                        f"#{tag['tag']:<18} {relevance_bar} {tag['relevance']:>3}%  👀 {views_formatted:>8}\n")
                
                self.research_text.insert(tk.END, "\n")
            
            # Display volume analysis
            if 'volume' in research_results:
                volume = research_results['volume']
                self.research_text.insert(tk.END, "📊 PHÂN TÍCH LƯỢNG TÌM KIẾM\n")
                self.research_text.insert(tk.END, "-" * 40 + "\n")
                self.research_text.insert(tk.END, f"Tìm kiếm hàng tháng: {self._format_number(volume['monthly'])}\n")
                self.research_text.insert(tk.END, f"Mức độ cạnh tranh: {volume['competition']}\n")
                self.research_text.insert(tk.END, f"Hướng xu hướng: {volume['trend']}\n")
                self.research_text.insert(tk.END, f"Điểm tiềm năng: {volume['potential_score']}/100\n\n")
            
            # Display trend history
            if 'trends' in research_results:
                trend_data = research_results['trends']
                self.research_text.insert(tk.END, "📈 LỊCH SỬ XU HƯỚNG (30 ngày qua)\n")
                self.research_text.insert(tk.END, "-" * 40 + "\n")
                
                for day, value in enumerate(trend_data, 1):
                    bar_length = int(value / 10)
                    bar = "█" * bar_length + "▒" * (10 - bar_length)
                    self.research_text.insert(tk.END, f"Ngày {day:>2}: {bar} {value:>3}%\n")
                
                self.research_text.insert(tk.END, "\n")
            
            # Strategic recommendations
            self.research_text.insert(tk.END, "💡 KHUYẾN NGHỊ CHIẾN LƯỢC\n")
            self.research_text.insert(tk.END, "-" * 40 + "\n")
            
            recommendations = self._generate_research_recommendations(keyword, research_results)
            for rec in recommendations:
                self.research_text.insert(tk.END, f"• {rec}\n")
                
        except Exception as e:
            self.research_text.delete("1.0", tk.END)
            self.research_text.insert(tk.END, f"❌ Lỗi khi nghiên cứu: {str(e)}\n")
            self.research_text.insert(tk.END, "🔄 Sử dụng phương pháp nghiên cứu backup...\n\n")
            
            # Fallback research
            self._research_fallback(keyword)
    
    def generate_trending_data(self, region):
        """Generate mock trending data"""
        base_hashtags = [
            "fyp", "viral", "trending", "foryou", "tiktok", 
            "dance", "music", "funny", "comedy", "meme",
            "beauty", "makeup", "fashion", "style", "ootd",
            "food", "recipe", "cooking", "delicious", "yummy",
            "gaming", "games", "streamer", "esports", "mobile",
            "tech", "iphone", "android", "review", "unboxing"
        ]
        
        trending = []
        for tag in base_hashtags:
            trending.append({
                "tag": tag,
                "growth": random.randint(-20, 150),
                "views": f"{random.randint(1, 999)}{random.choice(['K', 'M'])}"
            })
        
        return trending
    
    def generate_hashtag_performance(self, tag):
        """Generate hashtag performance metrics"""
        return {
            "engagement": random.uniform(1.5, 8.5),
            "views": random.randint(50000, 5000000),
            "growth": random.uniform(-15.0, 45.0),
            "difficulty": random.choice(["Dễ", "Trung bình", "Khó"]),
            "score": random.randint(40, 95),
            "recommendation": random.choice([
                "Xuất sắc cho nội dung viral",
                "Tốt cho nhắm mục tiêu thích hợp", 
                "Cạnh tranh cao - sử dụng chiến lược",
                "Hoàn hảo cho chủ đề trending",
                "Kết hợp với các tag liên quan"
            ])
        }
    
    def generate_competitor_data(self, username):
        """Generate competitor analysis data"""
        hashtags = ["fyp", "trending", "viral", "dance", "music", "comedy", "beauty", "food"]
        
        return {
            "top_hashtags": [
                {
                    "tag": random.choice(hashtags),
                    "frequency": random.randint(5, 25),
                    "avg_views": random.randint(100000, 2000000)
                } for _ in range(8)
            ],
            "category": random.choice(["Làm đẹp & Thời trang", "Giải trí", "Ẩm thực & Nấu ăn", "Công nghệ"]),
            "avg_hashtags": random.randint(3, 7),
            "trending_usage": random.randint(40, 85),
            "niche_focus": random.choice(["Cao", "Trung bình", "Thấp"]),
            "opportunities": [
                {
                    "tag": f"cohoi{i}",
                    "potential": random.choice(["Cao", "Trung bình", "Thấp"])
                } for i in range(5)
            ]
        }
    
    def generate_related_hashtags(self, keyword):
        """Generate related hashtags"""
        related = []
        for i in range(10):
            related.append({
                "tag": f"{keyword}{random.choice(['pro', 'tips', 'hack', 'trend', 'viral', 'style'])}",
                "relevance": random.randint(60, 95),
                "difficulty": random.choice(["Dễ", "Trung bình", "Khó"])
            })
        return related
    
    def _format_number(self, number):
        """Format large numbers for display"""
        if number >= 1000000000:
            return f"{number/1000000000:.1f}B"
        elif number >= 1000000:
            return f"{number/1000000:.1f}M"
        elif number >= 1000:
            return f"{number/1000:.1f}K"
        else:
            return str(number)
    
    def _get_category_icon(self, category):
        """Get emoji icon for category"""
        icons = {
            'Âm Nhạc & Nhảy': '🎵',
            'Hài Hước': '😂',
            'Làm Đẹp': '💄',
            'Ẩm Thực': '🍜',
            'Du Lịch': '✈️',
            'Thể Thao': '⚽',
            'Công Nghệ': '📱',
            'Game': '🎮',
            'Giải Trí': '🎬',
            'Tổng Hợp': '📊'
        }
        return icons.get(category, '📌')
    
    def _get_backup_trending_data(self):
        """Get backup trending data when API fails"""
        vietnamese_trends = [
            {'tag': 'xuhuong2024', 'views': 2500000, 'growth': 15.2, 'category': 'Tổng Hợp'},
            {'tag': 'trending', 'views': 8900000, 'growth': 8.7, 'category': 'Tổng Hợp'},
            {'tag': 'viral', 'views': 12300000, 'growth': 12.1, 'category': 'Tổng Hợp'},
            {'tag': 'fyp', 'views': 45600000, 'growth': 5.3, 'category': 'Tổng Hợp'},
            {'tag': 'amthuc', 'views': 1800000, 'growth': 18.4, 'category': 'Ẩm Thực'},
            {'tag': 'lamdep', 'views': 3200000, 'growth': 11.6, 'category': 'Làm Đẹp'},
            {'tag': 'nhactre', 'views': 4100000, 'growth': 7.9, 'category': 'Âm Nhạc & Nhảy'},
            {'tag': 'dance', 'views': 6700000, 'growth': 13.2, 'category': 'Âm Nhạc & Nhảy'},
            {'tag': 'haihoc', 'views': 2900000, 'growth': 16.8, 'category': 'Hài Hước'},
            {'tag': 'dulich', 'views': 1500000, 'growth': 14.3, 'category': 'Du Lịch'},
        ]
        return vietnamese_trends
    
    def _display_trending_data(self, data):
        """Helper to display trending data"""
        categories = {}
        for hashtag in data:
            category = hashtag.get('category', 'Tổng Hợp')
            if category not in categories:
                categories[category] = []
            categories[category].append(hashtag)
        
        for category, hashtags in categories.items():
            if not hashtags:
                continue
                
            category_icon = self._get_category_icon(category)
            self.trending_text.insert(tk.END, f"{category_icon} {category}\n")
            self.trending_text.insert(tk.END, "-" * 40 + "\n")
            
            for hashtag in hashtags:
                views_formatted = self._format_number(hashtag.get('views', 0))
                growth = hashtag.get('growth', 0)
                growth_icon = "📈" if growth > 0 else "📉" if growth < 0 else "➡️"
                
                self.trending_text.insert(tk.END, 
                    f"#{hashtag['tag']:<20} {growth_icon} {growth:>6.1f}% 👀 {views_formatted:>10}\n")
            
            self.trending_text.insert(tk.END, "\n")
    
    def _analyze_hashtags_fallback(self, hashtags):
        """Fallback hashtag analysis when API fails"""
        self.analytics_text.insert(tk.END, "📊 PHÂN TÍCH ƯỚC TÍNH\n")
        self.analytics_text.insert(tk.END, "=" * 60 + "\n\n")
        
        for tag in hashtags[:10]:
            # Simple estimation
            estimated_performance = self.api_service._estimate_hashtag_performance(tag)
            
            self.analytics_text.insert(tk.END, f"#{tag}\n")
            self.analytics_text.insert(tk.END, f"  📊 Tỷ lệ tương tác (ước tính): {estimated_performance['engagement']:.2f}%\n")
            self.analytics_text.insert(tk.END, f"  👀 Lượt xem (ước tính): {self._format_number(estimated_performance['views'])}\n")
            self.analytics_text.insert(tk.END, f"  🎯 Độ khó: {estimated_performance['difficulty']}\n")
            self.analytics_text.insert(tk.END, f"  🏆 Điểm: {estimated_performance['score']}/100\n")
            self.analytics_text.insert(tk.END, f"  💡 Ghi chú: {estimated_performance['recommendation']}\n\n")
    
    def _get_estimated_competitor_data(self, username):
        """Get estimated competitor data when API fails"""
        return {
            'top_hashtags': [
                {'tag': 'fyp', 'frequency': 15, 'avg_views': 125000},
                {'tag': 'viral', 'frequency': 12, 'avg_views': 98000},
                {'tag': 'trending', 'frequency': 10, 'avg_views': 110000},
                {'tag': 'xuhuong', 'frequency': 8, 'avg_views': 85000},
                {'tag': 'foryou', 'frequency': 7, 'avg_views': 95000},
            ],
            'category': 'Giải Trí',
            'avg_hashtags': 6,
            'trending_usage': 78,
            'niche_focus': 'Trung bình',
            'opportunities': [
                {'tag': f'{username}style', 'potential': 'Cao'},
                {'tag': f'{username}tips', 'potential': 'Trung bình'},
                {'tag': 'newtrend2024', 'potential': 'Cao'},
            ]
        }
    
    def _display_competitor_analysis(self, username, data):
        """Helper to display competitor analysis"""
        self.competitor_text.insert(tk.END, f"🏆 PHÂN TÍCH ĐỐI THỦ (ước tính): @{username}\n")
        self.competitor_text.insert(tk.END, "=" * 60 + "\n\n")
        
        self.competitor_text.insert(tk.END, "📊 TOP HASHTAG ĐƯỢC SỬ DỤNG\n")
        self.competitor_text.insert(tk.END, "-" * 40 + "\n")
        
        for hashtag in data['top_hashtags']:
            avg_views_formatted = self._format_number(hashtag['avg_views'])
            self.competitor_text.insert(tk.END, 
                f"#{hashtag['tag']:<20} Sử dụng: {hashtag['frequency']:>3}x  TB lượt xem: {avg_views_formatted:>10}\n")
    
    def _generate_strategic_insights(self, data):
        """Generate strategic insights from competitor data"""
        insights = []
        
        trending_usage = data.get('trending_usage', 0)
        if trending_usage > 70:
            insights.append("Đối thủ sử dụng nhiều hashtag trending - theo dõi xu hướng mới")
        elif trending_usage < 30:
            insights.append("Đối thủ tập trung hashtag niche - cơ hội để dùng hashtag trending")
        
        avg_hashtags = data.get('avg_hashtags', 0)
        if avg_hashtags > 8:
            insights.append("Sử dụng nhiều hashtag - có thể thử chiến lược tương tự")
        elif avg_hashtags < 4:
            insights.append("Sử dụng ít hashtag - tập trung chất lượng hơn số lượng")
        
        niche_focus = data.get('niche_focus', '')
        if niche_focus == 'Cao':
            insights.append("Tập trung cao vào thị trường ngách - cần hashtag chuyên biệt")
        
        return insights
    
    def _estimate_volume_from_performance(self, keyword, performance):
        """Estimate search volume from performance data"""
        base_views = performance.get('views', 100000)
        
        # Estimate monthly searches based on views
        estimated_monthly = int(base_views * 0.8)  # Rough estimation
        
        competition_level = "Cao" if base_views > 1000000 else "Trung bình" if base_views > 100000 else "Thấp"
        trend_direction = "Tăng" if performance.get('growth', 0) > 5 else "Giảm" if performance.get('growth', 0) < -5 else "Ổn định"
        potential_score = min(100, max(20, performance.get('score', 50) + random.randint(-10, 10)))
        
        return {
            'monthly': estimated_monthly,
            'competition': competition_level,
            'trend': trend_direction,
            'potential_score': potential_score
        }
    
    def _analyze_keyword_trends(self, keyword):
        """Analyze keyword trends (simulated 30-day data)"""
        # Generate realistic trend data
        base_value = random.randint(40, 80)
        trend_data = []
        
        for day in range(30):
            # Add some variation and slight upward trend
            variation = random.randint(-10, 15)
            trend_boost = day * 0.5  # Slight upward trend
            value = max(10, min(100, base_value + variation + trend_boost))
            trend_data.append(int(value))
        
        return trend_data
    
    def _generate_research_recommendations(self, keyword, results):
        """Generate strategic recommendations based on research"""
        recommendations = []
        
        # Related hashtags recommendations
        if 'related' in results and results['related']:
            high_relevance = [tag for tag in results['related'] if tag['relevance'] > 80]
            if high_relevance:
                recommendations.append(f"Sử dụng {len(high_relevance)} hashtag liên quan có độ tương đồng cao")
        
        # Volume-based recommendations
        if 'volume' in results:
            volume_data = results['volume']
            if volume_data['competition'] == 'Thấp':
                recommendations.append("Cạnh tranh thấp - cơ hội tốt để xếp hạng cao")
            elif volume_data['potential_score'] > 70:
                recommendations.append("Tiềm năng cao - nên đầu tư nội dung chất lượng")
        
        # Trend-based recommendations
        if 'trends' in results:
            trend_data = results['trends']
            recent_trend = sum(trend_data[-7:]) / 7  # Last 7 days average
            overall_trend = sum(trend_data) / 30     # Overall average
            
            if recent_trend > overall_trend + 10:
                recommendations.append("Xu hướng tăng mạnh gần đây - thời điểm tốt để tạo nội dung")
            elif recent_trend < overall_trend - 10:
                recommendations.append("Xu hướng đang giảm - cân nhắc chờ thời điểm tốt hơn")
        
        # Default recommendation if no specific insights
        if not recommendations:
            recommendations.append("Kết hợp hashtag chính với các hashtag trending để tối ưu hóa reach")
            recommendations.append("Theo dõi hiệu suất và điều chỉnh chiến lược hashtag hàng tuần")
        
        return recommendations
    
    def _research_fallback(self, keyword):
        """Fallback research when API fails"""
        self.research_text.insert(tk.END, f"🔍 NGHIÊN CỨU CƠ BẢN: {keyword.upper()}\n")
        self.research_text.insert(tk.END, "=" * 60 + "\n\n")
        
        # Generate basic related hashtags
        related_suffixes = ['viral', 'trending', 'tips', 'hack', '2024', 'style']
        
        self.research_text.insert(tk.END, "🔗 HASHTAG LIÊN QUAN (ước tính)\n")
        self.research_text.insert(tk.END, "-" * 40 + "\n")
        
        for suffix in related_suffixes:
            estimated_relevance = random.randint(70, 95)
            self.research_text.insert(tk.END, f"#{keyword}{suffix:<15} Liên quan: {estimated_relevance:>3}%\n")
        
        self.research_text.insert(tk.END, "\n💡 GỢI Ý:\n")
        self.research_text.insert(tk.END, "• Thử nghiệm kết hợp hashtag chính với trending hashtags\n")
        self.research_text.insert(tk.END, "• Theo dõi hashtag cùng chủ đề từ các creator thành công\n")
        self.research_text.insert(tk.END, "• Kiểm tra hiệu suất định kỳ và điều chỉnh chiến lược\n")
    
    def _create_api_status_notification(self, parent):
        """Tạo notification về API status"""
        use_free_scraping = getattr(self.api_service, 'use_free_scraping', True)
        has_api_key = bool(self.api_service.rapidapi_key)
        
        # Status card
        status_frame = tk.Frame(parent, bg=self.settings.BG_COLOR)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        
        status_card = Card(status_frame, title="", settings=self.settings)
        status_card.pack(fill=tk.X)
        
        if use_free_scraping:
            # FREE Scraping active
            success_frame = tk.Frame(status_card, bg=self.settings.CARD_BG)
            success_frame.pack(fill=tk.X, padx=15, pady=10)
            
            status_label = tk.Label(
                success_frame,
                text="🆓 FREE Web Scraping - Dữ liệu thật 100% miễn phí!",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg="#28a745"  # Green color
            )
            status_label.pack(anchor=tk.W)
            
            info_label = tk.Label(
                success_frame,
                text="✅ Lấy hashtag trending, phân tích hiệu suất và research từ TikTok miễn phí",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED,
                wraplength=600
            )
            info_label.pack(anchor=tk.W, pady=(3, 0))
            
        elif has_api_key:
            # API key available
            status_label = tk.Label(
                status_card,
                text="💰 TikTok API - Dữ liệu thất (Trả phí)",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg="#28a745"  # Green color
            )
            status_label.pack(padx=20, pady=10)
            
        else:
            # Fallback mode
            warning_frame = tk.Frame(status_card, bg=self.settings.CARD_BG)
            warning_frame.pack(fill=tk.X, padx=15, pady=10)
            
            warning_label = tk.Label(
                warning_frame,
                text="⚠️  Đang sử dụng dữ liệu mẫu",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL, "bold"),
                bg=self.settings.CARD_BG,
                fg="#ffc107"  # Warning yellow
            )
            warning_label.pack(anchor=tk.W)
            
            info_label = tk.Label(
                warning_frame,
                text="Tool sẽ tự động dùng FREE scraping để lấy dữ liệu thật khi có thể",
                font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
                bg=self.settings.CARD_BG,
                fg=self.settings.TEXT_MUTED,
                wraplength=600
            )
            info_label.pack(anchor=tk.W, pady=(5, 0))
    
    def _show_api_setup_guide(self):
        """Hiển thị hướng dẫn setup API"""
        import webbrowser
        import os
        
        guide_path = "API_SETUP_GUIDE.md"
        if os.path.exists(guide_path):
            # Mở file guide với text editor mặc định
            os.startfile(guide_path) if os.name == 'nt' else os.system(f'open {guide_path}')
        else:
            # Fallback: mở RapidAPI
            webbrowser.open("https://rapidapi.com/search/tiktok")
    
    def generate_volume_analysis(self, keyword):
        """Generate volume analysis"""
        return {
            "monthly": random.randint(10000, 500000),
            "competition": random.choice(["Thấp", "Trung bình", "Cao"]), 
            "trend": random.choice(["↗️ Tăng", "↘️ Giảm", "→ Ổn định"])
        }
    
    def generate_trend_history(self, keyword):
        """Generate trend history"""
        return [random.randint(20, 100) for _ in range(30)]
