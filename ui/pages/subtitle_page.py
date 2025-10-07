#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Subtitle Extraction Page - Basic Version
Trang tách subtitle từ video TikTok - Version cơ bản
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
from core.subtitle_extractor import SubtitleExtractor
from ui.components.button import RoundedButton
from ui.components.card import Card


class SubtitlePage(tk.Frame):
    """Subtitle extraction page - Basic version"""
    
    def __init__(self, parent, settings):
        super().__init__(parent, bg=settings.BG_COLOR)
        self.settings = settings
        self.subtitle_extractor = None  # Lazy load when needed
        self.current_subtitle_data = None
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all widgets with scrollable content"""
        # Main container with scrollbar
        main_container = tk.Frame(self, bg=self.settings.BG_COLOR)
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Create scrollable frame
        self._create_scrollable_frame(main_container)
        
        # Header
        self._create_header(self.scrollable_frame)
        
        # Content area
        content_frame = tk.Frame(self.scrollable_frame, bg=self.settings.BG_COLOR)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 0))
        
        # Input section
        self._create_input_section(content_frame)
        
        # Info và Preview side by side
        info_preview_frame = tk.Frame(content_frame, bg=self.settings.BG_COLOR)
        info_preview_frame.pack(fill=tk.BOTH, expand=True, pady=(15, 0))
        
        # Left - Info
        left_frame = tk.Frame(info_preview_frame, bg=self.settings.BG_COLOR)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self._create_subtitle_info(left_frame)
        
        # Right - Preview và Export
        right_frame = tk.Frame(info_preview_frame, bg=self.settings.BG_COLOR)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self._create_preview_section(right_frame)
        self._create_export_section(right_frame)
    
    def _create_scrollable_frame(self, parent):
        """Create scrollable frame for content"""
        # Canvas and scrollbar for scrolling
        self.canvas = tk.Canvas(parent, bg=self.settings.BG_COLOR, highlightthickness=0)
        self.v_scrollbar = tk.Scrollbar(parent, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=self.settings.BG_COLOR)
        
        # Configure scrolling
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        # Create window in canvas
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.v_scrollbar.set)
        
        # Pack scrollbar and canvas
        self.v_scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True, padx=(15, 0), pady=15)
        
        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def _bind_to_mousewheel(event):
            self.canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        def _unbind_from_mousewheel(event):
            self.canvas.unbind_all("<MouseWheel>")
        
        # Bind mouse wheel events
        self.canvas.bind('<Enter>', _bind_to_mousewheel)
        self.canvas.bind('<Leave>', _unbind_from_mousewheel)
        
        # Update canvas scroll region when window size changes
        def _configure_canvas_scroll_region(event):
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
            
        # Update canvas window width when canvas size changes
        def _configure_canvas_window(event):
            canvas_width = event.width
            self.canvas.itemconfig(self.canvas_window, width=canvas_width-20)
            
        self.canvas.bind('<Configure>', _configure_canvas_window)
        self.scrollable_frame.bind('<Configure>', _configure_canvas_scroll_region)
    
    def _create_header(self, parent):
        """Create page header"""
        header_card = Card(parent, title="🎬 Tách Subtitle TikTok", settings=self.settings)
        header_card.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(
            header_card,
            text="Tách subtitle/caption từ video TikTok với nhiều ngôn ngữ",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED,
            anchor=tk.W
        ).pack(padx=20, pady=(0, 15))
    
    def _create_input_section(self, parent):
        """Create input section"""
        input_card = Card(parent, title="📥 Nhập Link Video", settings=self.settings)
        input_card.pack(fill=tk.X, pady=(0, 15))
        
        # Cookie notice
        notice_frame = tk.Frame(input_card, bg="#1E4D76", relief=tk.SOLID, bd=1)
        notice_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        tk.Label(
            notice_frame,
            text="🍪 Tip: Login TikTok trên Chrome để tách subtitle tốt hơn. Xem COOKIES_GUIDE.md",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg="#1E4D76",
            fg="#FFFFFF",
            anchor=tk.W
        ).pack(padx=10, pady=8)
        
        # URL input frame
        url_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        url_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        # URL entry
        self.url_entry = tk.Entry(
            url_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_NORMAL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            insertbackground=self.settings.ACCENT_COLOR,
            relief=tk.SOLID,
            bd=2
        )
        self.url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=(0, 10))
        self.url_entry.insert(0, "Paste TikTok video URL...")
        self.url_entry.bind('<FocusIn>', self._on_entry_focus_in)
        self.url_entry.bind('<FocusOut>', self._on_entry_focus_out)
        
        # Extract button
        RoundedButton(
            url_frame,
            text="🎯 Tách Subtitle",
            command=self.extract_subtitle,
            bg=self.settings.ACCENT_COLOR,
            settings=self.settings
        ).pack(side=tk.RIGHT)
        
        # Language selection
        lang_frame = tk.Frame(input_card, bg=self.settings.CARD_BG)
        lang_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        tk.Label(
            lang_frame,
            text="🌍 Ngôn ngữ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        # Language selection as buttons
        self.language_var = tk.StringVar(value="vie-VN")
        
        RoundedButton(
            lang_frame,
            text="🇻🇳 Tiếng Việt",
            command=lambda: self.select_language("vie-VN"),
            bg="#E91E63",
            settings=self.settings,
            width=12
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        RoundedButton(
            lang_frame,
            text="🇺🇸 Tiếng Anh", 
            command=lambda: self.select_language("eng-US"),
            bg="#2196F3",
            settings=self.settings,
            width=12
        ).pack(side=tk.LEFT, padx=(0, 15))
        
        # Current selection indicator
        self.selected_lang_label = tk.Label(
            lang_frame,
            text="(Tiếng Việt)",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        )
        self.selected_lang_label.pack(side=tk.LEFT)
    
    def _create_subtitle_info(self, parent):
        """Create subtitle info section"""
        info_card = Card(parent, title="ℹ️ Thông Tin", settings=self.settings)
        info_card.pack(fill=tk.BOTH, expand=True)
        
        # Info labels
        info_frame = tk.Frame(info_card, bg=self.settings.CARD_BG)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
        
        self.info_labels = {}
        
        # Status
        status_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            status_frame,
            text="📊 Trạng thái:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['status_label'] = tk.Label(
            status_frame,
            text="Chờ xử lý...",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['status_label'].pack(side=tk.RIGHT)
        
        # Video ID
        id_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        id_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            id_frame,
            text="🎬 Video ID:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['video_id_label'] = tk.Label(
            id_frame,
            text="N/A",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['video_id_label'].pack(side=tk.RIGHT)
        
        # Author
        author_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        author_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            author_frame,
            text="👤 Tác giả:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['author_label'] = tk.Label(
            author_frame,
            text="N/A",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['author_label'].pack(side=tk.RIGHT)
        
        # Duration
        duration_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        duration_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            duration_frame,
            text="⏱️ Thời lượng:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['duration_label'] = tk.Label(
            duration_frame,
            text="N/A",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['duration_label'].pack(side=tk.RIGHT)
        
        # Language
        lang_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        lang_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            lang_frame,
            text="🌍 Ngôn ngữ:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['language_label'] = tk.Label(
            lang_frame,
            text="N/A",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['language_label'].pack(side=tk.RIGHT)
        
        # Segments
        segments_frame = tk.Frame(info_frame, bg=self.settings.CARD_BG)
        segments_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            segments_frame,
            text="📝 Đoạn:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT)
        
        self.info_labels['segments_label'] = tk.Label(
            segments_frame,
            text="N/A",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.TEXT_MUTED
        )
        self.info_labels['segments_label'].pack(side=tk.RIGHT)
    
    def _create_preview_section(self, parent):
        """Create preview section"""
        preview_card = Card(parent, title="👀 Xem Trước", settings=self.settings)
        preview_card.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Preview text area with scrollbar
        preview_text_frame = tk.Frame(preview_card, bg=self.settings.CARD_BG)
        preview_text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))
        
        scrollbar = tk.Scrollbar(preview_text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.preview_text = tk.Text(
            preview_text_frame,
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.BG_COLOR,
            fg=self.settings.FG_COLOR,
            relief=tk.SOLID,
            bd=2,
            wrap=tk.WORD,
            height=15,
            yscrollcommand=scrollbar.set,
            state=tk.DISABLED
        )
        self.preview_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.preview_text.yview)
        
        # Format selection buttons
        format_frame = tk.Frame(preview_card, bg=self.settings.CARD_BG)
        format_frame.pack(fill=tk.X, padx=20, pady=(0, 10))
        
        tk.Label(
            format_frame,
            text="📋 Định dạng hiển thị:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.FG_COLOR
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        # Format selection variable
        self.preview_format = tk.StringVar(value="srt")
        
        RoundedButton(
            format_frame,
            text="SRT",
            command=lambda: self.change_preview_format("srt"),
            bg="#4CAF50",
            settings=self.settings,
            width=8
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        RoundedButton(
            format_frame,
            text="VTT",
            command=lambda: self.change_preview_format("vtt"),
            bg="#2196F3",
            settings=self.settings,
            width=8
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        RoundedButton(
            format_frame,
            text="TXT",
            command=lambda: self.change_preview_format("txt"),
            bg="#FF9800",
            settings=self.settings,
            width=8
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        RoundedButton(
            format_frame,
            text="JSON",
            command=lambda: self.change_preview_format("json"),
            bg="#9C27B0",
            settings=self.settings,
            width=8
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        # Current format indicator
        self.format_indicator = tk.Label(
            format_frame,
            text="(SRT)",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        )
        self.format_indicator.pack(side=tk.LEFT)
        
        # Action buttons
        btn_frame = tk.Frame(preview_card, bg=self.settings.CARD_BG)
        btn_frame.pack(fill=tk.X, padx=20, pady=(10, 15))
        
        RoundedButton(
            btn_frame,
            text="✏️ Chỉnh Sửa",
            command=self.toggle_edit_mode,
            bg=self.settings.SECONDARY_ACCENT,
            settings=self.settings
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        RoundedButton(
            btn_frame,
            text="🔄 Reset",
            command=self.reset_preview,
            bg=self.settings.BG_COLOR,
            settings=self.settings
        ).pack(side=tk.LEFT)
    
    def _create_export_section(self, parent):
        """Create export section"""
        export_card = Card(parent, title="💾 Xuất Subtitle", settings=self.settings)
        export_card.pack(fill=tk.X, pady=(15, 0))
        
        # Quick Actions - Nổi bật ở trên
        quick_frame = tk.Frame(export_card, bg=self.settings.CARD_BG)
        quick_frame.pack(fill=tk.X, padx=20, pady=(0, 15))
        
        tk.Label(
            quick_frame,
            text="⚡ Thao tác nhanh:",
            font=(self.settings.FONT_FAMILY, self.settings.FONT_SIZE_SMALL, "bold"),
            bg=self.settings.CARD_BG,
            fg=self.settings.ACCENT_COLOR
        ).pack(side=tk.LEFT, padx=(0, 15))
        
        RoundedButton(
            quick_frame,
            text="💾 Lưu File",
            command=self.quick_save,
            bg="#4CAF50",
            settings=self.settings,
            width=12
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        RoundedButton(
            quick_frame,
            text="📁 Mở Thư Mục",
            command=self.open_downloads_folder,
            bg="#FF5722",
            settings=self.settings,
            width=12
        ).pack(side=tk.LEFT)
        

    
    def select_language(self, language):
        """Select language for subtitle extraction"""
        self.language_var.set(language)
        
        # Update label indicator
        if language == "vie-VN":
            self.selected_lang_label.config(text="(Tiếng Việt)")
        elif language == "eng-US":
            self.selected_lang_label.config(text="(Tiếng Anh)")
        else:
            self.selected_lang_label.config(text=f"({language})")
    
    def change_preview_format(self, format_type):
        """Change preview format and update display"""
        self.preview_format.set(format_type)
        
        # Update format indicator
        format_names = {
            "srt": "SRT",
            "vtt": "VTT", 
            "txt": "TXT",
            "json": "JSON"
        }
        self.format_indicator.config(text=f"({format_names.get(format_type, format_type.upper())})")
        
        # Re-render preview if we have data
        if self.current_subtitle_data:
            self._update_preview_with_format(self.current_subtitle_data, format_type)
    
    def _update_preview_with_format(self, subtitle_data, format_type):
        """Update preview with specific format"""
        self.preview_text.config(state=tk.NORMAL)
        self.preview_text.delete('1.0', tk.END)
        
        try:
            if format_type == "srt":
                content = self._format_as_srt(subtitle_data)
            elif format_type == "vtt":
                content = self._format_as_vtt(subtitle_data)
            elif format_type == "txt":
                content = self._format_as_txt(subtitle_data)
            elif format_type == "json":
                content = self._format_as_json(subtitle_data)
            else:
                content = subtitle_data.get('subtitle_text', 'Không có nội dung')
            
            self.preview_text.insert('1.0', content)
        except Exception as e:
            self.preview_text.insert('1.0', f"Lỗi hiển thị format {format_type}: {e}")
        
        self.preview_text.config(state=tk.DISABLED)
    
    def _format_as_srt(self, subtitle_data):
        """Format subtitle as SRT"""
        segments = subtitle_data.get('subtitle_segments', [])
        if not segments:
            return subtitle_data.get('subtitle_text', 'Không có subtitle')
        
        srt_content = []
        for i, segment in enumerate(segments, 1):
            start_time = self._format_time_srt(segment.get('start_time', 0))
            end_time = self._format_time_srt(segment.get('end_time', 0))
            text = segment.get('text', '')
            
            srt_content.append(f"{i}\n{start_time} --> {end_time}\n{text}\n")
        
        return '\n'.join(srt_content)
    
    def _format_as_vtt(self, subtitle_data):
        """Format subtitle as VTT"""
        segments = subtitle_data.get('subtitle_segments', [])
        if not segments:
            return f"WEBVTT\n\n{subtitle_data.get('subtitle_text', 'Không có subtitle')}"
        
        vtt_content = ["WEBVTT\n"]
        for segment in segments:
            start_time = self._format_time_vtt(segment.get('start_time', 0))
            end_time = self._format_time_vtt(segment.get('end_time', 0))
            text = segment.get('text', '')
            
            vtt_content.append(f"{start_time} --> {end_time}\n{text}\n")
        
        return '\n'.join(vtt_content)
    
    def _format_as_txt(self, subtitle_data):
        """Format subtitle as plain text"""
        return subtitle_data.get('subtitle_text', 'Không có nội dung')
    
    def _format_as_json(self, subtitle_data):
        """Format subtitle as JSON"""
        import json
        return json.dumps(subtitle_data, ensure_ascii=False, indent=2)
    
    def _format_time_srt(self, seconds):
        """Format time for SRT (HH:MM:SS,mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def _format_time_vtt(self, seconds):
        """Format time for VTT (HH:MM:SS.mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millis:03d}"
    
    def _on_entry_focus_in(self, event):
        """Handle entry focus in"""
        if self.url_entry.get() == "Paste TikTok video URL...":
            self.url_entry.delete(0, tk.END)
            self.url_entry.config(fg=self.settings.FG_COLOR)
    
    def _on_entry_focus_out(self, event):
        """Handle entry focus out"""
        if not self.url_entry.get().strip():
            self.url_entry.insert(0, "Paste TikTok video URL...")
            self.url_entry.config(fg=self.settings.TEXT_MUTED)
    
    def extract_subtitle(self):
        """Extract subtitle from video URL"""
        url = self.url_entry.get().strip()
        
        if not url or url == "Paste TikTok video URL...":
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập URL video TikTok!")
            return
        
        # Update status
        self.info_labels['status_label'].config(text="⏳ Đang xử lý...", fg="#FFA500")
        self.update_idletasks()
        
        # Run extraction in thread
        thread = threading.Thread(target=self._extract_subtitle_thread, args=(url,))
        thread.daemon = True
        thread.start()
    
    def _extract_subtitle_thread(self, url):
        """Extract subtitle in background thread"""
        try:
            # Lazy load extractor when needed
            if self.subtitle_extractor is None:
                self.subtitle_extractor = SubtitleExtractor()
            
            # Get selected language preference
            selected_lang = self.language_var.get()
            
            # Extract subtitles
            subtitle_data = self.subtitle_extractor.extract_subtitle_from_url(url)
            
            # Handle language selection
            if selected_lang != "all" and selected_lang != "auto":
                # User selected specific language
                if subtitle_data.get('all_subtitles') and selected_lang in subtitle_data['all_subtitles']:
                    # Use selected language as primary
                    lang_subtitle = subtitle_data['all_subtitles'][selected_lang]
                    subtitle_data['subtitle_text'] = lang_subtitle['content']
                    subtitle_data['subtitle_segments'] = lang_subtitle['segments']
                    subtitle_data['language'] = selected_lang
                    subtitle_data['selected_language'] = selected_lang
                else:
                    # Selected language not available
                    available_langs = subtitle_data.get('available_languages', [])
                    if available_langs:
                        self.after(0, lambda: messagebox.showwarning(
                            "Ngôn ngữ không có", 
                            f"Không tìm thấy subtitle {selected_lang}.\nCó sẵn: {', '.join(available_langs)}"
                        ))
            
            self.after(0, self._update_subtitle_data, subtitle_data)
        except Exception as e:
            self.after(0, lambda: messagebox.showerror("Lỗi", f"Không thể tách subtitle: {e}"))
            self.after(0, lambda: self.info_labels['status_label'].config(text="❌ Lỗi", fg="#F44336"))
    
    def _update_subtitle_data(self, subtitle_data):
        """Update UI with subtitle data"""
        self.current_subtitle_data = subtitle_data
        
        if subtitle_data.get('success'):
            # Update info labels
            self.info_labels['video_id_label'].config(text=subtitle_data.get('video_id', 'N/A')[:15])
            self.info_labels['author_label'].config(text=subtitle_data.get('author', 'N/A'))
            
            duration = subtitle_data.get('duration', 0)
            self.info_labels['duration_label'].config(text=f"{duration}s" if duration else "N/A")
            
            # Display language info with multi-language support
            current_lang = subtitle_data.get('language', 'unknown')
            available_langs = subtitle_data.get('available_languages', [])
            
            if len(available_langs) > 1:
                lang_text = f"{current_lang} ({len(available_langs)} ngôn ngữ)"
            else:
                lang_text = current_lang
            
            self.info_labels['language_label'].config(text=lang_text)
            
            segments_count = len(subtitle_data.get('subtitle_segments', []))
            self.info_labels['segments_label'].config(
                text=f"{segments_count} đoạn" if segments_count else "Full text"
            )
            
            # Update status
            if subtitle_data.get('has_subtitle'):
                self.info_labels['status_label'].config(text="✅ Thành công", fg="#4CAF50")
                
                # Update preview
                self._update_preview(subtitle_data)
            else:
                self.info_labels['status_label'].config(text="⚠️ Không có subtitle", fg="#FF9800")
                self._update_preview({'subtitle_text': subtitle_data.get('video_caption', 'Không tìm thấy subtitle.')})
        else:
            self.info_labels['status_label'].config(text="❌ Lỗi", fg="#F44336")
            error_msg = subtitle_data.get('error', 'Unknown error')
            self._update_preview({'subtitle_text': f"Lỗi: {error_msg}"})
    
    def _update_preview(self, subtitle_data):
        """Update preview text with selected format"""
        current_format = getattr(self, 'preview_format', tk.StringVar(value="srt")).get()
        self._update_preview_with_format(subtitle_data, current_format)
    
    def toggle_edit_mode(self):
        """Toggle edit mode for preview"""
        if self.preview_text['state'] == tk.DISABLED:
            self.preview_text.config(state=tk.NORMAL)
            messagebox.showinfo("Chế độ chỉnh sửa", "Bạn có thể chỉnh sửa subtitle. Nhấn Reset để hoàn tác.")
        else:
            self.preview_text.config(state=tk.DISABLED)
    
    def reset_preview(self):
        """Reset preview to original content"""
        if self.current_subtitle_data:
            self._update_preview(self.current_subtitle_data)
            self.preview_text.config(state=tk.DISABLED)
    
    def export_subtitle(self, format_type, auto_save=False):
        """Export subtitle to file"""
        if not self.current_subtitle_data or not self.current_subtitle_data.get('success'):
            messagebox.showwarning("Cảnh báo", "Chưa có subtitle để xuất!")
            return
        
        try:
            # Check if multiple languages available
            all_subtitles = self.current_subtitle_data.get('all_subtitles', {})
            if len(all_subtitles) > 1 and not auto_save:
                result = messagebox.askyesnocancel(
                    "Nhiều ngôn ngữ", 
                    f"Video có {len(all_subtitles)} ngôn ngữ: {', '.join(all_subtitles.keys())}\n\n"
                    "Yes: Xuất tất cả ngôn ngữ\n"
                    "No: Chỉ xuất ngôn ngữ hiện tại\n"
                    "Cancel: Hủy bỏ"
                )
                
                if result is None:  # Cancel
                    return
                elif result:  # Yes - Export all languages
                    self.export_all_languages(format_type)
                    return
            
            # Export current language only
            if auto_save:
                video_id = self.current_subtitle_data.get('video_id', 'subtitle')
                lang = self.current_subtitle_data.get('language', 'unknown')
                filename = f"subtitle_{video_id}_{lang}.{format_type}"
                filepath = os.path.join('downloads', 'subtitles', filename)
            else:
                lang = self.current_subtitle_data.get('language', 'unknown')
                filepath = filedialog.asksaveasfilename(
                    defaultextension=f".{format_type}",
                    filetypes=[(f"{format_type.upper()} files", f"*.{format_type}"), ("All files", "*.*")],
                    initialfile=f"subtitle_{self.current_subtitle_data.get('video_id', 'video')}_{lang}.{format_type}"
                )
            
            if filepath:
                success = self.subtitle_extractor.save_subtitle_file(
                    self.current_subtitle_data,
                    filepath,
                    format_type
                )
                
                if success:
                    if not auto_save:
                        messagebox.showinfo("Thành công", f"Đã lưu subtitle:\n{filepath}")
                else:
                    messagebox.showerror("Lỗi", "Không thể lưu file subtitle!")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất subtitle: {e}")
    
    def export_all_languages(self, format_type):
        """Export subtitles for all available languages"""
        if not self.current_subtitle_data:
            return
            
        try:
            # Select directory
            output_dir = filedialog.askdirectory(title="Chọn thư mục lưu subtitle")
            if not output_dir:
                return
                
            # Get video URL to use extractor's export function
            url = self.url_entry.get().strip()
            if not url or url == "Paste TikTok video URL...":
                messagebox.showerror("Lỗi", "URL video không hợp lệ!")
                return
                
            # Export all languages
            self.subtitle_extractor.export_all_languages(url, output_dir, format_type)
            
            all_subtitles = self.current_subtitle_data.get('all_subtitles', {})
            messagebox.showinfo(
                "Xuất thành công", 
                f"Đã xuất {len(all_subtitles)} ngôn ngữ:\n{', '.join(all_subtitles.keys())}"
            )
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất đa ngôn ngữ: {e}")
    
    def export_all_formats(self):
        """Export subtitle in all formats"""
        if not self.current_subtitle_data or not self.current_subtitle_data.get('success'):
            messagebox.showwarning("Cảnh báo", "Chưa có subtitle để xuất!")
            return
        
        try:
            # Select directory
            directory = filedialog.askdirectory(title="Chọn thư mục lưu subtitle")
            if not directory:
                return
            
            formats = ['srt', 'vtt', 'txt', 'json']
            success_count = 0
            video_id = self.current_subtitle_data.get('video_id', 'subtitle')
            
            for format_type in formats:
                filepath = os.path.join(directory, f"subtitle_{video_id}.{format_type}")
                if self.subtitle_extractor.save_subtitle_file(
                    self.current_subtitle_data,
                    filepath,
                    format_type
                ):
                    success_count += 1
            
            messagebox.showinfo("Hoàn tất", f"Đã xuất {success_count}/{len(formats)} file subtitle!")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất tất cả formats: {e}")
    
    def quick_save(self):
        """Smart save subtitle in selected format to subtitles_output folder"""
        if not self.current_subtitle_data or not self.current_subtitle_data.get('success'):
            messagebox.showwarning("Cảnh báo", "Chưa có subtitle để lưu!")
            return
            
        try:
            # Get selected format from preview
            format_type = getattr(self, 'preview_format', tk.StringVar(value="srt")).get()
            
            # Create output directory
            output_dir = r"D:\Tool\subtitles_output"
            os.makedirs(output_dir, exist_ok=True)
            
            video_id = self.current_subtitle_data.get('video_id', 'subtitle')
            lang = self.current_subtitle_data.get('language', 'unknown')
            
            # Get selected language preference
            selected_lang = getattr(self, 'language_var', tk.StringVar()).get()
            if selected_lang and selected_lang != "all" and selected_lang != "auto":
                lang = selected_lang
            
            # Create default filename
            default_name = f"subtitle_{video_id}_{lang}"
            
            # Ask user for custom filename
            from tkinter import simpledialog
            custom_name = simpledialog.askstring(
                "Đặt tên file",
                f"Nhập tên file (không cần phần mở rộng):\n\nĐịnh dạng: {format_type.upper()}",
                initialvalue=default_name
            )
            
            if not custom_name:  # User cancelled
                return
                
            # Clean filename (remove invalid chars)
            import re
            clean_name = re.sub(r'[<>:"/\\|?*]', '_', custom_name)
            
            # Create final filename with extension
            filename = f"{clean_name}.{format_type}"
            filepath = os.path.join(output_dir, filename)
            
            # Save using the selected format
            success = self.subtitle_extractor.save_subtitle_file(
                self.current_subtitle_data,
                filepath,
                format_type
            )
            
            if success:
                messagebox.showinfo("Lưu Thành Công", 
                    f"Đã lưu subtitle định dạng {format_type.upper()}:\n{filename}\n\n"
                    f"Vào thư mục: {output_dir}")
            else:
                messagebox.showerror("Lỗi", "Không thể lưu file subtitle!")
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu file: {e}")
    
    def open_downloads_folder(self):
        """Open subtitles_output folder in file explorer"""
        try:
            output_dir = r"D:\Tool\subtitles_output"
            os.makedirs(output_dir, exist_ok=True)
            
            # Count files in directory
            file_count = len([f for f in os.listdir(output_dir) if f.endswith(('.srt', '.vtt', '.txt', '.json'))])
            
            import subprocess
            import platform
            
            if platform.system() == 'Windows':
                subprocess.run(['explorer', output_dir])
            elif platform.system() == 'Darwin':  # macOS
                subprocess.run(['open', output_dir])
            else:  # Linux
                subprocess.run(['xdg-open', output_dir])
                
            # Show info without dialog (as requested)
            # messagebox.showinfo("Mở Thư Mục", 
            #     f"Đã mở thư mục subtitle:\n{output_dir}\n\n"
            #     f"Có {file_count} file subtitle trong thư mục.")
                
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở thư mục: {e}")