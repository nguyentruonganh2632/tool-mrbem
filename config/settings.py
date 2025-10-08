"""
Application Settings - Cấu hình tập trung
"""

class AppSettings:
    """Cài đặt ứng dụng"""
    
    # App Information
    APP_TITLE = "MrBem.Shop - Tools"
    APP_VERSION = "1.0.1"
    APP_AUTHOR = "MrBem.Shop"
    
    # Window Settings (Tối ưu kích thước)
    WINDOW_WIDTH = 1280
    WINDOW_HEIGHT = 900
    WINDOW_SIZE = f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}"
    MIN_WIDTH = 1100
    MIN_HEIGHT = 750
    
    # Header Settings (Cân đối)
    HEADER_HEIGHT = 100
    SIDEBAR_WIDTH = 250
    
    # Theme Colors - Space Blue Theme (Xanh Không Gian) - Tăng độ tương phản
    BG_COLOR = "#0A1929"          # Xanh đậm không gian (Navy Blue)
    CARD_BG = "#1A3A52"           # Xanh card sáng hơn (tăng độ sáng)
    FG_COLOR = "#FFFFFF"          # Chữ trắng tinh
    ACCENT_COLOR = "#3399FF"      # Xanh dương sáng - màu nhấn
    PRIMARY_BLUE = "#007bff"      # Xanh primary bootstrap
    SECONDARY_ACCENT = "#00BCD4"  # Xanh ngọc - màu nhấn phụ
    BUTTON_COLOR = "#007bff"      # Màu nút chính
    SUCCESS_COLOR = "#28a745"     # Xanh lá success
    ERROR_COLOR = "#dc3545"       # Đỏ error
    WARNING_COLOR = "#ffc107"     # Vàng warning
    BUTTON_HOVER = "#2A7FCC"      # Màu hover button
    BORDER_COLOR = "#2E5984"      # Viền xanh sáng hơn (tăng contrast)
    TEXT_MUTED = "#CFD8DC"        # Text phụ sáng hơn để dễ đọc
    SIDEBAR_BG = "#0D1B2A"        # Sidebar tối hơn bg
    SIDEBAR_HOVER = "#1E3A52"     # Hover sidebar sáng hơn
    SIDEBAR_ACTIVE = "#2A5080"    # Active menu item sáng hơn
    
    # Fonts (Tăng kích thước và độ đậm để dễ đọc hơn)
    FONT_FAMILY = "Segoe UI"
    FONT_EMOJI = "Segoe UI Emoji"  # Font cho emoji hiển thị đẹp
    FONT_SIZE_SMALL = 9      # Tăng thêm 1px để rõ hơn
    FONT_SIZE_NORMAL = 10     # Tăng thêm 1px
    FONT_SIZE_MEDIUM = 11     # Tăng thêm 1px
    FONT_SIZE_LARGE = 12      # Tăng thêm 1px
    FONT_SIZE_HEADER = 18     # Tăng thêm 2px
    FONT_SIZE_TITLE = 26      # Tăng thêm 4px
    FONT_WEIGHT_BOLD = "bold"
    FONT_WEIGHT_NORMAL = "normal"
    
    # Padding & Spacing (Cân đối và thoáng)
    PADDING_SMALL = 10
    PADDING_NORMAL = 15
    PADDING_LARGE = 25
    
    # Border Settings (Viền vừa phải)
    BORDER_WIDTH_THIN = 1
    BORDER_WIDTH_NORMAL = 2
    BORDER_WIDTH_THICK = 3
    
    # File Paths
    DOWNLOAD_FOLDER = "Video Đã Tải Xuống"
    COOKIES_FILE = "dist/cookies.json"
    
    # API Settings
    REQUEST_TIMEOUT = 10
    MAX_RETRIES = 3
    
    # Speech Recognition (Tiếng Việt)
    SPEECH_TIMEOUT = 10
    SPEECH_PHRASE_LIMIT = 30
    SPEECH_LANGUAGES = {
        "vi-VN": "🇻🇳 Tiếng Việt",
        "en-US": "en Tiếng Anh",
        "zh-CN": "🇨🇳 Tiếng Trung",
    }
    
    # Text to Speech (Tiếng Việt)
    TTS_LANGUAGES = {
        "vi": "🇻🇳 Tiếng Việt",
        "en": "en Tiếng Anh",
        "ja": "🇯🇵 Tiếng Nhật",
        "ko": "🇰🇷 Tiếng Hàn",
        "CN": "🇨🇳 Tiếng Trung",
        "th": "🇹🇭 Tiếng Thái",
    }
    TTS_SPEED_MIN = 0.5
    TTS_SPEED_MAX = 2.0
    TTS_SPEED_DEFAULT = 1.0
    
    # Trend Research
    TREND_REGIONS = {
        "vn": "🇻🇳 Việt Nam",
        "global": "🌏 Global",
        "us": "🇺🇸 US",
        "th": "🇹🇭 Thailand",
        "id": "🇮🇩 Indonesia",
    }
    
    # Content Types
    CONTENT_TYPES = {
        "caption": "Caption ngắn",
        "script": "Kịch bản video",
        "description": "Mô tả chi tiết",
        "cta": "Call-to-action",
    }
    
    # Platforms
    PLATFORMS = {
        "tiktok": "TikTok",
        "youtube": "YouTube",
        "instagram": "Instagram",
    }
    
    # Hashtag Strategies
    HASHTAG_STRATEGIES = {
        "balanced": "Cân bằng",
        "viral": "Viral",
        "niche": "Niche",
    }
