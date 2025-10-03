# 📖 Hướng dẫn lấy Cookies cho Douyin và Instagram

## 🍪 Tại sao cần Cookies?

Douyin và Instagram Reels yêu cầu đăng nhập để tải một số video. Cookies giúp ứng dụng xác thực bạn đã đăng nhập, cho phép tải video với chất lượng gốc.

## 🔧 Cách lấy Cookies

### Phương pháp 1: Chrome Developer Tools (Khuyến nghị)

#### Cho Douyin:
1. Mở trình duyệt Chrome
2. Truy cập https://www.douyin.com và đăng nhập
3. Nhấn **F12** để mở Developer Tools
4. Chọn tab **Application** (hoặc **Ứng dụng**)
5. Bên trái, mở **Storage** → **Cookies** → **https://www.douyin.com**
6. Bạn sẽ thấy danh sách cookies, tìm các cookies quan trọng:
   - `sessionid`
   - `sid_guard`
   - `sid_tt`
   - `__ac_nonce`
7. Copy theo định dạng: `name1=value1; name2=value2`
   
   Ví dụ:
   ```
   sessionid=abc123xyz; sid_guard=def456; sid_tt=ghi789
   ```

#### Cho Instagram:
1. Mở trình duyệt Chrome
2. Truy cập https://www.instagram.com và đăng nhập
3. Nhấn **F12** để mở Developer Tools
4. Chọn tab **Application** (hoặc **Ứng dụng**)
5. Bên trái, mở **Storage** → **Cookies** → **https://www.instagram.com**
6. Tìm các cookies quan trọng:
   - `sessionid`
   - `csrftoken`
   - `ds_user_id`
7. Copy theo định dạng: `name1=value1; name2=value2`
   
   Ví dụ:
   ```
   sessionid=abc123xyz; csrftoken=def456; ds_user_id=789012
   ```

### Phương pháp 2: Extension "Get cookies.txt LOCALLY"

1. Cài extension: [Get cookies.txt LOCALLY](https://chrome.google.com/webstore/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc)
2. Đăng nhập vào Douyin/Instagram
3. Click vào icon extension
4. Copy toàn bộ cookies (định dạng Netscape hoặc JSON đều được)
5. Dán vào ứng dụng

### Phương pháp 3: Export Cookie thủ công (Network Tab)

1. Mở Chrome và đăng nhập Douyin/Instagram
2. Nhấn **F12** → Tab **Network**
3. Reload trang (Ctrl+R)
4. Click vào request đầu tiên (thường là tên domain)
5. Tìm phần **Request Headers** → **Cookie**
6. Copy toàn bộ chuỗi cookie
7. Dán vào ứng dụng

## 📝 Định dạng Cookie hỗ trợ

Ứng dụng hỗ trợ nhiều định dạng:

### Format 1: Chuỗi key=value (Khuyến nghị)
```
sessionid=abc123; csrftoken=xyz789; ds_user_id=456
```

### Format 2: JSON
```json
{
  "sessionid": "abc123",
  "csrftoken": "xyz789",
  "ds_user_id": "456"
}
```

### Format 3: Netscape (từ extension)
```
# Netscape HTTP Cookie File
.instagram.com	TRUE	/	FALSE	0	sessionid	abc123
.instagram.com	TRUE	/	FALSE	0	csrftoken	xyz789
```

## ⚠️ Lưu ý quan trọng

1. **Bảo mật**: 
   - Cookies là thông tin nhạy cảm, **không chia sẻ** với người khác
   - Cookies được lưu cục bộ trên máy tính của bạn
   - File lưu: `cookies.json` trong thư mục app

2. **Thời hạn**:
   - Cookies có thể hết hạn sau vài ngày/tuần
   - Nếu gặp lỗi, hãy lấy cookies mới

3. **Cookies quan trọng nhất**:
   - Douyin: `sessionid`, `sid_guard`, `sid_tt`
   - Instagram: `sessionid`, `csrftoken`, `ds_user_id`

4. **Không bắt buộc**:
   - TikTok và Facebook Reels **không cần** cookies
   - Chỉ Douyin và Instagram mới cần cookies

## 🎯 Các cookies cần thiết

### Douyin (抖音)
```
Cookies tối thiểu cần:
- sessionid: ID phiên đăng nhập
- sid_guard: Token bảo mật
- sid_tt: Session TikTok/Douyin
- __ac_nonce: Nonce chống CSRF

Optional nhưng nên có:
- odin_tt: Device ID
- passport_csrf_token: CSRF token
```

### Instagram
```
Cookies tối thiểu cần:
- sessionid: ID phiên đăng nhập
- csrftoken: Token bảo mật CSRF
- ds_user_id: User ID

Optional nhưng nên có:
- ig_did: Instagram Device ID
- mid: Machine ID
- rur: Routing info
```

## 🐛 Troubleshooting

### Lỗi: "Fresh cookies are needed"
→ Cookies đã hết hạn, lấy cookies mới

### Lỗi: "Could not copy Chrome cookie database"
→ Đóng Chrome và thử lại, hoặc dùng cookies thủ công

### Video vẫn không tải được
→ Kiểm tra:
1. Đã đăng nhập đúng tài khoản chưa?
2. Cookies có đầy đủ không?
3. Thử tải video công khai khác

## 💡 Tips

1. **Lấy toàn bộ cookies** thay vì chỉ một vài cái
2. **Đăng nhập lại** nếu cookies không hoạt động
3. **Dùng Chrome** thay vì Edge (ít lỗi hơn)
4. **Đóng Chrome** khi lấy cookies từ database

## 📞 Hỗ trợ

Nếu gặp vấn đề:
1. Kiểm tra đã đăng nhập chưa
2. Thử lại với cookies mới
3. Thử video công khai khác
4. Liên hệ developer

---

Made with ❤️ | Powered by yt-dlp
