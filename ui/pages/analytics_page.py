"""
Analytics Page - Phân tích video
"""
import tkinter as tk
from tkinter import messagebox
from ui.components import Card, RoundedButton, ScrollableText, ScrollableContainer
from core.video_analyzer import VideoAnalyzer
from utils import FileHandler


class AnalyticsPage:
    """Page Phân Tích Video"""
    
    def __init__(self, parent, settings):
        self.parent = parent
        self.settings = settings
        self.analyzer = VideoAnalyzer()
        self.video_path = None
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
        header_card = Card(content, title="📊 Phân Tích Video", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 10))
        
        desc = tk.Label(
            header_card,
            text="Đánh Giá Metadata Và Chất Lượng Video TikTok",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        desc.pack(padx=20, pady=(0, 15))
        
        # Input card
        input_card = Card(content, title="📁 Chọn Video", settings=self.settings)
        input_card.pack(fill=tk.X, pady=(0, 10))
        
        self.file_label = tk.Label(
            input_card,
            text="Chưa Chọn File",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.file_label.pack(pady=10)
        
        btn_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        btn_frame.pack(pady=(0, 15))
        
        RoundedButton(
            btn_frame,
            text="📂 Chọn Video",
            command=self.select_video,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        RoundedButton(
            btn_frame,
            text="🔍 Phân Tích",
            command=self.analyze_video,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=5)
        
        # Results card
        result_card = Card(content, title="📈 Kết quả phân tích", settings=self.settings)
        result_card.pack(fill=tk.BOTH, expand=True)
        
        self.result_text = ScrollableText(result_card, height=15, settings=self.settings)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
    
    def select_video(self):
        """Chọn video"""
        video_path = FileHandler.select_video()
        if video_path:
            self.video_path = video_path
            filename = video_path.split("/")[-1]
            self.file_label.config(
                text=f"✅ {filename}",
                fg=self.settings.SUCCESS_COLOR
            )
    
    def analyze_video(self):
        """Phân Tích Video"""
        if not self.video_path:
            messagebox.showwarning("Cảnh Báo", "Vui Lòng Chọn Video Trước!")
            return
        
        result = self.analyzer.analyze(self.video_path)
        
        if result["success"]:
            analysis = result["data"]
            
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert(tk.END, "📊 PHÂN TÍCH VIDEO\n")
            self.result_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Basic info
            self.result_text.insert(tk.END, "📁 THÔNG TIN CƠ BẢN:\n")
            self.result_text.insert(tk.END, f"  File: {analysis['filename']}\n")
            self.result_text.insert(tk.END, f"  Kích thước: {analysis['size']}\n")
            self.result_text.insert(tk.END, f"  Độ dài: {analysis['duration']}\n")
            self.result_text.insert(tk.END, f"  Độ phân giải: {analysis['resolution']}\n")
            self.result_text.insert(tk.END, f"  FPS: {analysis['fps']}\n")
            self.result_text.insert(tk.END, f"  Codec: {analysis['codec']}\n\n")
            
            # Quality scores
            quality = analysis.get('quality_scores', {})
            self.result_text.insert(tk.END, "⭐ ĐÁNH GIÁ CHẤT LƯỢNG:\n")
            self.result_text.insert(tk.END, f"  📊 Tổng thể: {quality.get('overall', 'N/A')}/10\n")
            self.result_text.insert(tk.END, f"  🎬 Video: {quality.get('video', 'N/A')}/10\n")
            self.result_text.insert(tk.END, f"  🔊 Audio: {quality.get('audio', 'N/A')}/10\n")
            self.result_text.insert(tk.END, f"  ⚡ Bitrate: {quality.get('bitrate', 'N/A')}/10\n\n")
            
            # Recommendations
            recommendations = analysis.get('recommendations', [])
            if recommendations:
                self.result_text.insert(tk.END, "💡 KHUYẾN NGHỊ:\n")
                for rec in recommendations:
                    self.result_text.insert(tk.END, f"  • {rec}\n")
                self.result_text.insert(tk.END, "\n")
            
            # TikTok compliance
            compliance = analysis.get('tiktok_compliance', {})
            self.result_text.insert(tk.END, "✅ TUÂN THỦ TIKTOK:\n")
            self.result_text.insert(tk.END, f"  Độ dài: {'✅' if compliance.get('duration_ok') else '❌'}\n")
            self.result_text.insert(tk.END, f"  Độ phân giải: {'✅' if compliance.get('resolution_ok') else '❌'}\n")
            self.result_text.insert(tk.END, f"  Tỷ lệ: {'✅' if compliance.get('aspect_ratio_ok') else '❌'}\n")
            self.result_text.insert(tk.END, f"  Kích thước: {'✅' if compliance.get('size_ok') else '❌'}\n")
            
            messagebox.showinfo("Thành công", "Phân tích hoàn tất!")
        else:
            messagebox.showerror("Lỗi", result["error"])
