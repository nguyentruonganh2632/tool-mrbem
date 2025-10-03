"""
File Handler - Xử lý file operations
"""
from tkinter import filedialog, messagebox
from pathlib import Path


class FileHandler:
    """Helper class cho file operations"""
    
    @staticmethod
    def save_text(content, default_name="output.txt", title="Lưu file"):
        """Lưu text vào file"""
        if not content or not content.strip():
            messagebox.showwarning("Cảnh báo", "Không có nội dung để lưu!")
            return None
        
        filename = filedialog.asksaveasfilename(
            title=title,
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=default_name
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Thành công", f"Đã lưu vào:\n{filename}")
                return filename
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu file:\n{str(e)}")
                return None
        return None
    
    @staticmethod
    def open_text(title="Chọn file"):
        """Mở và đọc text file"""
        filename = filedialog.askopenfilename(
            title=title,
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                return content
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể đọc file:\n{str(e)}")
                return None
        return None
    
    @staticmethod
    def save_audio(content_bytes, default_name="audio.mp3", title="Lưu audio"):
        """Lưu audio file"""
        filename = filedialog.asksaveasfilename(
            title=title,
            defaultextension=".mp3",
            filetypes=[("MP3 Audio", "*.mp3"), ("All files", "*.*")],
            initialfile=default_name
        )
        
        if filename:
            try:
                with open(filename, 'wb') as f:
                    f.write(content_bytes)
                messagebox.showinfo("Thành công", f"Đã lưu audio:\n{filename}")
                return filename
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu audio:\n{str(e)}")
                return None
        return None
    
    @staticmethod
    def select_video(title="Chọn video"):
        """Chọn video file"""
        filename = filedialog.askopenfilename(
            title=title,
            filetypes=[
                ("Video files", "*.mp4 *.avi *.mov *.mkv *.flv"),
                ("All files", "*.*")
            ]
        )
        return filename
    
    @staticmethod
    def ensure_dir(directory):
        """Tạo thư mục nếu chưa tồn tại"""
        Path(directory).mkdir(parents=True, exist_ok=True)
