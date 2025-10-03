"""
Clipboard Helper - Xử lý clipboard operations
"""
from tkinter import messagebox


class ClipboardHelper:
    """Helper class cho clipboard operations"""
    
    @staticmethod
    def copy_to_clipboard(root, text):
        """Copy text vào clipboard"""
        if not text or not text.strip():
            messagebox.showwarning("Cảnh báo", "Không có nội dung để copy!")
            return False
        
        try:
            root.clipboard_clear()
            root.clipboard_append(text)
            messagebox.showinfo("Thành công", "Đã copy vào clipboard!")
            return True
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể copy:\n{str(e)}")
            return False
