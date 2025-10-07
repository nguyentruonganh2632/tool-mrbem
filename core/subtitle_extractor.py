#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TikTok Subtitle Extractor Service
Tách subtit        # Check cache with normalized URL
        if normalized_url in self.cache:
            cached_data, timestamp = self.cache[normalized_url]
            if datetime.now() - timestamp < self.cache_duration:
                print("[SUCCESS] Using cached subtitle data")
                return cached_data
        
        try:
            # Extract video ID from normalized URL
            video_id = self._extract_video_id(normalized_url) từ video TikTok sử dụng cookies từ Chrome
"""

import os
import re
import json
import requests
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import time
from core.chrome_cookies import get_tiktok_cookies


class SubtitleExtractor:
    """Service để extract subtitle từ TikTok video sử dụng Chrome cookies"""
    
    def __init__(self):
        """Initialize subtitle extractor"""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
        
        # Load cookies from Chrome
        self._load_chrome_cookies()
        
        # Cache để tránh extract lại
        self.cache = {}
        self.cache_duration = timedelta(minutes=30)
    
    def _load_chrome_cookies(self):
        """Load cookies từ Chrome browser - No admin required"""
        try:
            print("[INFO] Loading cookies from Chrome...")
            
            # Method 1: Try our custom cookie reader (no admin needed)
            try:
                cookies = get_tiktok_cookies()
                
                if cookies:
                    for cookie in cookies:
                        self.session.cookies.set(
                            cookie['name'],
                            cookie['value'],
                            domain=cookie.get('domain', '.tiktok.com')
                        )
                    
                    print(f"[SUCCESS] Loaded {len(cookies)} cookies from Chrome")
                    return
            except Exception as e:
                print(f"[WARNING] Could not auto-load cookies: {e}")
            
            # Method 2: Fallback to manual cookies file
            cookies_file = "cookies.json"
            if os.path.exists(cookies_file):
                print(f"[INFO] Loading cookies from {cookies_file}...")
                with open(cookies_file, 'r') as f:
                    cookies_data = json.load(f)
                    
                for cookie in cookies_data:
                    self.session.cookies.set(
                        cookie.get('name'),
                        cookie.get('value'),
                        domain=cookie.get('domain', '.tiktok.com')
                    )
                
                print(f"[SUCCESS] Loaded {len(cookies_data)} cookies from file")
                return
            
            print("[WARNING] No cookies found. Please login to TikTok on Chrome first.")
                
        except Exception as e:
            print(f"[ERROR] Cookie loading error: {e}")
    
    def extract_subtitle_from_url(self, video_url: str) -> Dict:
        """
        Extract subtitle từ TikTok video URL
        
        Args:
            video_url: URL của video TikTok
            
        Returns:
            Dict với subtitle data, metadata
        """
        print(f"[INFO] Extracting subtitle from: {video_url}")
        
        # Validate and normalize URL
        normalized_url = self._normalize_tiktok_url(video_url)
        if not normalized_url:
            return self._create_error_response("Invalid TikTok URL format")
        
        # Check cache with normalized URL
        if normalized_url in self.cache:
            cached_data, timestamp = self.cache[normalized_url]
            if datetime.now() - timestamp < self.cache_duration:
                print("[SUCCESS] Using cached subtitle data")
                return cached_data
        
        try:
            # Extract video ID
            video_id = self._extract_video_id(video_url)
            if not video_id:
                return self._create_error_response("Invalid TikTok URL")
            
            print(f"[INFO] Video ID: {video_id}")
            
            # Get video data
            video_data = self._fetch_video_data(video_id)
            
            if not video_data or not video_data.get('id'):
                # Fallback: Create minimal response with video ID
                print("[WARNING] Could not fetch full video data, using minimal fallback")
                subtitle_result = {
                    'success': True,
                    'has_subtitle': False,
                    'subtitle_text': '',
                    'subtitle_segments': [],
                    'video_caption': 'Video không có subtitle hoặc không thể truy cập. Có thể video là private hoặc đã bị xóa.',
                    'language': 'unknown',
                    'duration': 0,
                    'author': 'unknown',
                    'video_id': video_id,
                    'extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                return subtitle_result
            
            # Extract subtitle/caption
            subtitle_result = self._extract_subtitle_data(video_data, video_url)
            
            # Cache result
            self.cache[normalized_url] = (subtitle_result, datetime.now())
            
            return subtitle_result
            
        except Exception as e:
            print(f"[ERROR] Error extracting subtitle: {e}")
            import traceback
            traceback.print_exc()
            return self._create_error_response(str(e))
    
    def _extract_video_id(self, url: str) -> Optional[str]:
        """Extract video ID from TikTok URL - Enhanced with shortlink support"""
        
        # Step 1: Expand short URLs first
        expanded_url = self._expand_shortlink(url)
        if expanded_url and expanded_url != url:
            print(f"[INFO] Expanded short URL: {url} -> {expanded_url}")
            url = expanded_url
        
        # Step 2: Extract video ID from various URL patterns
        patterns = [
            r'video/(\d+)',                          # Standard video URLs
            r'/v/(\d+)',                             # Alternative video format
            r'tiktok\.com/@[^/]+/video/(\d+)',       # Full user video URLs
            r'vm\.tiktok\.com/([A-Za-z0-9]+)',       # VM short links
            r'vt\.tiktok\.com/([A-Za-z0-9]+)',       # VT short links
            r't\.tiktok\.com/([A-Za-z0-9]+)',        # T short links
            r'tiktok\.com/t/([A-Za-z0-9]+)',         # Alternative t format
            r'www\.tiktok\.com/.*video[=/](\d+)',    # Various video ID patterns
            r'item_id=(\d+)',                        # Query parameter format
            r'id=(\d+)',                             # Simple ID format
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                video_id = match.group(1)
                print(f"[INFO] Extracted video ID: {video_id}")
                return video_id
        
        print(f"[WARNING] Could not extract video ID from URL: {url}")
        return None
    
    def _expand_shortlink(self, url: str) -> Optional[str]:
        """Expand TikTok short links to full URLs"""
        try:
            # Check if it's a short link
            shortlink_domains = ['vm.tiktok.com', 'vt.tiktok.com', 't.tiktok.com']
            is_shortlink = any(domain in url for domain in shortlink_domains)
            
            if not is_shortlink:
                return url
            
            print(f"[INFO] Expanding short link: {url}")
            
            # Follow redirects to get final URL
            response = self.session.head(url, allow_redirects=True, timeout=10)
            final_url = response.url
            
            print(f"[INFO] Final URL: {final_url}")
            return final_url
            
        except Exception as e:
            print(f"[WARNING] Could not expand short link {url}: {e}")
            return url
    
    def _normalize_tiktok_url(self, url: str) -> Optional[str]:
        """Normalize and validate TikTok URL"""
        try:
            # Remove whitespace
            url = url.strip()
            
            # Add protocol if missing
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            # Valid TikTok domains
            valid_domains = [
                'tiktok.com',
                'www.tiktok.com', 
                'vm.tiktok.com',
                'vt.tiktok.com',
                't.tiktok.com',
                'mobile.tiktok.com'
            ]
            
            # Check if URL contains valid TikTok domain
            is_valid = any(domain in url for domain in valid_domains)
            
            if not is_valid:
                print(f"[WARNING] Invalid TikTok domain in URL: {url}")
                return None
                
            print(f"[INFO] Normalized URL: {url}")
            return url
            
        except Exception as e:
            print(f"[ERROR] URL normalization failed: {e}")
            return None
    
    def _fetch_video_data(self, video_id: str) -> Optional[Dict]:
        """Fetch video data from TikTok - OPTIMIZED ORDER"""
        try:
            # Method 1: Direct API (FASTEST if cookies work)
            print("[INFO] Trying API endpoint first...")
            api_data = self._fetch_from_api(video_id)
            if api_data and api_data.get('id'):
                print("[SUCCESS] Success from API!")
                return api_data
            
            # Method 2: Scrape from page directly (most reliable)
            print("[INFO] Trying page scraping...")
            page_data = self._scrape_video_page_direct(video_id)
            if page_data and page_data.get('id'):
                print("[SUCCESS] Success from page scraping!")
                return page_data
            
            # Method 3: Try alternate scraping (last resort)
            print("[INFO] Trying alternate scraping...")
            alt_data = self._scrape_video_page(video_id)
            if alt_data and alt_data.get('id'):
                print("[SUCCESS] Success from alternate scraping!")
                return alt_data
            
            print("[ERROR] All methods failed")
            return None
            
        except Exception as e:
            print(f"[WARNING] Error fetching video data: {e}")
            return None
    
    def _fetch_from_api(self, video_id: str) -> Optional[Dict]:
        """Fetch from TikTok API with optimized headers"""
        try:
            api_url = f"https://www.tiktok.com/api/item/detail/?itemId={video_id}"
            
            # Enhanced headers for API
            api_headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/json, text/plain, */*',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Referer': f'https://www.tiktok.com/@user/video/{video_id}',
                'X-Requested-With': 'XMLHttpRequest',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Site': 'same-origin',
            }
            
            response = self.session.get(api_url, headers=api_headers, timeout=10)
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    return data.get('itemInfo', {}).get('itemStruct', {})
                except Exception as e:
                    print(f"[WARNING] API JSON parse error: {e}")
            else:
                print(f"[WARNING] API returned {response.status_code}")
            
            return None
            
        except Exception as e:
            print(f"[WARNING] API fetch error: {e}")
            return None
    
    def _scrape_video_page_direct(self, video_id: str) -> Optional[Dict]:
        """Scrape video page directly for metadata - OPTIMIZED ORDER"""
        try:
            # Construct a simple video URL
            url = f"https://www.tiktok.com/@user/video/{video_id}"
            
            # Let requests handle compression automatically
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Cache-Control': 'no-cache',
                'Referer': 'https://www.tiktok.com/'
            }
            
            response = self.session.get(url, headers=headers, timeout=15)
            
            if response.status_code == 200:
                html = response.text
                
                # Debug: Check if we got readable HTML - FIXED CASE SENSITIVITY
                html_indicators = ['<html>', '<script>', '<div>', 'DOCTYPE', '<head>', '<body>']
                if len(html) < 1000 or not any(tag.lower() in html.lower() for tag in html_indicators):
                    print(f"[WARNING] Response seems to be compressed or invalid HTML (length: {len(html)})")
                    return None
                
                print(f"[SUCCESS] Got readable HTML content ({len(html)} chars)")
                
                # METHOD 1: __NEXT_DATA__ (NEWEST - Most reliable for new TikTok)
                next_data_matches = re.findall(
                    r'<script[^>]*id="__NEXT_DATA__"[^>]*type="application/json"[^>]*>(.*?)</script>', 
                    html, re.DOTALL
                )
                
                if next_data_matches:
                    try:
                        data = json.loads(next_data_matches[0])
                        video_data = data.get('props', {}).get('pageProps', {}).get('itemInfo', {}).get('itemStruct', {})
                        if video_data and video_data.get('id'):
                            print("[SUCCESS] Extracted from __NEXT_DATA__")
                            return video_data
                    except Exception as e:
                        print(f"[WARNING] Error parsing __NEXT_DATA__: {e}")
                
                # METHOD 2: __UNIVERSAL_DATA_FOR_REHYDRATION__ (Most common)
                universal_matches = re.findall(r'<script[^>]*id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', html, re.DOTALL)
                
                if universal_matches:
                    try:
                        data = json.loads(universal_matches[0])
                        
                        # Navigate the data structure
                        video_detail = data.get('__DEFAULT_SCOPE__', {}).get('webapp.video-detail', {})
                        if video_detail:
                            video_data = video_detail.get('itemInfo', {}).get('itemStruct', {})
                            if video_data and video_data.get('id'):
                                print("[SUCCESS] Extracted from __UNIVERSAL_DATA_FOR_REHYDRATION__")
                                return video_data
                    except Exception as e:
                        print(f"[WARNING] Error parsing UNIVERSAL_DATA: {e}")
                
                # METHOD 3: SIGI_STATE (Fallback)
                sigi_matches = re.findall(r'<script[^>]*id="SIGI_STATE"[^>]*>(.*?)</script>', html, re.DOTALL)
                
                if sigi_matches:
                    try:
                        data = json.loads(sigi_matches[0])
                        
                        # Try to find video data
                        item_module = data.get('ItemModule', {})
                        if item_module:
                            # Get first video item
                            for key, value in item_module.items():
                                if isinstance(value, dict) and value.get('id') == video_id:
                                    print("[SUCCESS] Extracted from SIGI_STATE (by ID)")
                                    return value
                                if isinstance(value, dict) and 'desc' in value:
                                    print("[SUCCESS] Extracted from SIGI_STATE (by desc)")
                                    return value
                    except Exception as e:
                        print(f"[WARNING] Error parsing SIGI_STATE: {e}")
                        
                print("[WARNING] No JSON data found in page")
            else:
                print(f"[WARNING] HTTP {response.status_code} - {url}")
            
            return None
            
        except Exception as e:
            print(f"[WARNING] Error scraping page direct: {e}")
            return None
    
    def _scrape_video_page(self, video_id: str) -> Optional[Dict]:
        """Scrape video page for subtitle data"""
        try:
            url = f"https://www.tiktok.com/@username/video/{video_id}"
            response = self.session.get(url, timeout=15)
            
            if response.status_code == 200:
                # Extract JSON data from page
                match = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__" type="application/json">(.*?)</script>', 
                                response.text, re.DOTALL)
                
                if match:
                    data = json.loads(match.group(1))
                    return data.get('__DEFAULT_SCOPE__', {}).get('webapp.video-detail', {})
            
            return None
            
        except Exception as e:
            print(f"[WARNING] Error scraping page: {e}")
            return None
    
    def _extract_subtitle_data(self, video_data: Dict, video_url: str = None) -> Dict:
        """Extract subtitle/caption from video data - ENHANCED MULTI-LANGUAGE"""
        result = {
            'success': True,
            'has_subtitle': False,
            'subtitle_text': '',
            'subtitle_segments': [],
            'video_caption': '',
            'language': 'unknown',
            'duration': 0,
            'author': '',
            'video_id': '',
            'extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            # NEW: Multi-language support
            'available_languages': [],
            'all_subtitles': {}
        }
        
        try:
            # Basic info
            result['video_id'] = video_data.get('id', '')
            result['author'] = video_data.get('author', {}).get('uniqueId', '')
            result['duration'] = video_data.get('video', {}).get('duration', 0)
            
            # Caption/Description
            desc = video_data.get('desc', '')
            result['video_caption'] = desc
            
            # Check for subtitle in video
            video_info = video_data.get('video', {})
            
            # Method 1: Auto-generated captions (ENHANCED MULTI-LANGUAGE)
            if 'subtitleInfos' in video_info:
                subtitles = video_info['subtitleInfos']
                
                if subtitles and len(subtitles) > 0:
                    result['has_subtitle'] = True
                    
                    print(f"🌍 Found {len(subtitles)} subtitle tracks:")
                    
                    # Process ALL subtitle tracks
                    for i, subtitle_info in enumerate(subtitles):
                        lang_code = subtitle_info.get('LanguageCodeName', f'unknown_{i}')
                        subtitle_url = subtitle_info.get('Url', '')
                        format_type = subtitle_info.get('Format', 'unknown')
                        
                        print(f"   Track {i+1}: {lang_code} ({format_type})")
                        result['available_languages'].append(lang_code)
                        
                        # Download subtitle content for this language
                        if subtitle_url:
                            subtitle_content = self._download_subtitle_file(subtitle_url, video_url)
                            
                            if subtitle_content:
                                segments = self._parse_subtitle_segments(subtitle_content)
                                
                                # Store in all_subtitles dict
                                result['all_subtitles'][lang_code] = {
                                    'content': subtitle_content,
                                    'segments': segments,
                                    'format': format_type,
                                    'url': subtitle_url
                                }
                                
                                # Set primary language (first successful one)
                                if not result['subtitle_text']:
                                    result['language'] = lang_code
                                    result['subtitle_text'] = subtitle_content
                                    result['subtitle_segments'] = segments
                    
                    print(f"[SUCCESS] Successfully processed {len(result['all_subtitles'])} languages: {list(result['all_subtitles'].keys())}")
            
            # Method 2: Text from stickers/effects
            if not result['has_subtitle'] and 'textExtra' in video_data:
                text_extras = video_data['textExtra']
                
                if text_extras:
                    texts = [item.get('hashtagName', '') or item.get('text', '') 
                            for item in text_extras]
                    result['subtitle_text'] = ' '.join(filter(None, texts))
                    result['has_subtitle'] = bool(result['subtitle_text'])
            
            # Method 3: Use video caption as fallback
            if not result['has_subtitle'] and desc:
                result['subtitle_text'] = desc
                result['has_subtitle'] = True
                result['language'] = 'caption'
            
            return result
            
        except Exception as e:
            print(f"[ERROR] Error extracting subtitle data: {e}")
            result['success'] = False
            result['error'] = str(e)
            return result
    
    def _download_subtitle_file(self, url: str, video_url: str = None) -> Optional[str]:
        """Download subtitle file từ URL với enhanced authentication"""
        try:
            # Enhanced headers để bypass 403 Forbidden
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/plain,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Referer': video_url or 'https://www.tiktok.com/',
                'Origin': 'https://www.tiktok.com',
                'Sec-Fetch-Dest': 'empty',
                'Sec-Fetch-Mode': 'cors', 
                'Sec-Fetch-Site': 'same-site',
                'Connection': 'keep-alive',
                'Cache-Control': 'no-cache'
            }
            
            # Multiple download strategies
            strategies = [
                {'headers': headers, 'name': 'Full headers'},
                {'headers': {'User-Agent': headers['User-Agent'], 'Referer': headers['Referer']}, 'name': 'Basic headers'},
                {'headers': {'User-Agent': headers['User-Agent']}, 'name': 'User-Agent only'},
                {'name': 'No headers'}
            ]
            
            for i, strategy in enumerate(strategies, 1):
                try:
                    print(f"🔄 Subtitle download attempt {i}/4 ({strategy['name']})...")
                    
                    if 'headers' in strategy:
                        response = self.session.get(url, timeout=15, headers=strategy['headers'])
                    else:
                        response = self.session.get(url, timeout=15)
                    
                    if response.status_code == 200:
                        content = response.text
                        if content and len(content) > 10:  # Valid content
                            print(f"[SUCCESS] Subtitle downloaded successfully ({len(content)} chars)")
                            return content
                        else:
                            print(f"[WARNING] Empty content")
                    elif response.status_code == 403:
                        print(f"[ERROR] 403 Forbidden with {strategy['name']}")
                        continue
                    else:
                        print(f"[ERROR] HTTP {response.status_code}")
                        continue
                        
                except requests.exceptions.RequestException as e:
                    print(f"[ERROR] Network error: {e}")
                    continue
                    
            print(f"[ERROR] All download attempts failed for subtitle URL")
            return None
            
        except Exception as e:
            print(f"[WARNING] Error downloading subtitle: {e}")
            return None
    
    def _parse_subtitle_segments(self, subtitle_content: str) -> List[Dict]:
        """Parse subtitle content thành segments với timestamps"""
        segments = []
        
        try:
            # Parse WebVTT format
            if 'WEBVTT' in subtitle_content:
                segments = self._parse_webvtt(subtitle_content)
            
            # Parse SRT format
            elif '-->' in subtitle_content:
                segments = self._parse_srt(subtitle_content)
            
            # Parse JSON format
            elif subtitle_content.startswith('{') or subtitle_content.startswith('['):
                segments = self._parse_json_subtitle(subtitle_content)
            
        except Exception as e:
            print(f"[WARNING] Error parsing segments: {e}")
        
        return segments
    
    def _parse_webvtt(self, content: str) -> List[Dict]:
        """Parse WebVTT subtitle format"""
        segments = []
        lines = content.split('\n')
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Look for timestamp line
            if '-->' in line:
                try:
                    times = line.split('-->')
                    start_time = times[0].strip()
                    end_time = times[1].strip().split()[0]
                    
                    # Get text (next non-empty lines)
                    i += 1
                    text_lines = []
                    
                    while i < len(lines) and lines[i].strip():
                        text_lines.append(lines[i].strip())
                        i += 1
                    
                    if text_lines:
                        segments.append({
                            'start': start_time,
                            'end': end_time,
                            'text': ' '.join(text_lines)
                        })
                
                except Exception as e:
                    print(f"[WARNING] Error parsing WebVTT line: {e}")
            
            i += 1
        
        return segments
    
    def _parse_srt(self, content: str) -> List[Dict]:
        """Parse SRT subtitle format"""
        segments = []
        blocks = content.strip().split('\n\n')
        
        for block in blocks:
            lines = block.split('\n')
            
            if len(lines) >= 3:
                try:
                    # Line 0: index
                    # Line 1: timestamps
                    # Line 2+: text
                    
                    times = lines[1].split('-->')
                    start_time = times[0].strip()
                    end_time = times[1].strip()
                    
                    text = ' '.join(lines[2:])
                    
                    segments.append({
                        'start': start_time,
                        'end': end_time,
                        'text': text
                    })
                
                except Exception as e:
                    print(f"[WARNING] Error parsing SRT block: {e}")
        
        return segments
    
    def _parse_json_subtitle(self, content: str) -> List[Dict]:
        """Parse JSON subtitle format"""
        try:
            data = json.loads(content)
            
            if isinstance(data, list):
                return [
                    {
                        'start': item.get('start', '00:00:00'),
                        'end': item.get('end', '00:00:00'),
                        'text': item.get('text', '')
                    }
                    for item in data
                ]
            
            elif isinstance(data, dict) and 'segments' in data:
                return data['segments']
        
        except Exception as e:
            print(f"[WARNING] Error parsing JSON subtitle: {e}")
        
        return []
    
    def _create_error_response(self, error_message: str) -> Dict:
        """Create error response"""
        return {
            'success': False,
            'has_subtitle': False,
            'error': error_message,
            'subtitle_text': '',
            'subtitle_segments': [],
            'extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def export_subtitle(self, subtitle_data: Dict, format: str = 'srt') -> str:
        """
        Export subtitle sang các format khác nhau
        
        Args:
            subtitle_data: Data từ extract_subtitle_from_url
            format: 'srt', 'vtt', 'txt', 'json'
            
        Returns:
            Subtitle content ở format yêu cầu
        """
        if not subtitle_data.get('success'):
            return ''
        
        if format.lower() == 'srt':
            return self._export_srt(subtitle_data)
        
        elif format.lower() == 'vtt':
            return self._export_vtt(subtitle_data)
        
        elif format.lower() == 'txt':
            return self._export_txt(subtitle_data)
        
        elif format.lower() == 'json':
            return self._export_json(subtitle_data)
        
        return ''
    
    def _export_srt(self, subtitle_data: Dict) -> str:
        """Export to SRT format"""
        if not subtitle_data.get('subtitle_segments'):
            # No segments, use full text
            text = subtitle_data.get('subtitle_text', '')
            if text:
                return f"1\n00:00:00,000 --> 00:00:10,000\n{text}\n"
            return ''
        
        srt_content = []
        
        for i, segment in enumerate(subtitle_data['subtitle_segments'], 1):
            start = segment['start'].replace('.', ',')
            end = segment['end'].replace('.', ',')
            text = segment['text']
            
            srt_content.append(f"{i}\n{start} --> {end}\n{text}\n")
        
        return '\n'.join(srt_content)
    
    def _export_vtt(self, subtitle_data: Dict) -> str:
        """Export to WebVTT format"""
        vtt_content = ["WEBVTT", ""]
        
        if not subtitle_data.get('subtitle_segments'):
            # No segments, use full text
            text = subtitle_data.get('subtitle_text', '')
            if text:
                vtt_content.append("00:00:00.000 --> 00:00:10.000")
                vtt_content.append(text)
                vtt_content.append("")
            
            return '\n'.join(vtt_content)
        
        for segment in subtitle_data['subtitle_segments']:
            start = segment['start']
            end = segment['end']
            text = segment['text']
            
            vtt_content.append(f"{start} --> {end}")
            vtt_content.append(text)
            vtt_content.append("")
        
        return '\n'.join(vtt_content)
    
    def _export_txt(self, subtitle_data: Dict) -> str:
        """Export to plain text format"""
        if subtitle_data.get('subtitle_segments'):
            texts = [seg['text'] for seg in subtitle_data['subtitle_segments']]
            return '\n'.join(texts)
        
        return subtitle_data.get('subtitle_text', '')
    
    def _export_json(self, subtitle_data: Dict) -> str:
        """Export to JSON format"""
        return json.dumps(subtitle_data, indent=2, ensure_ascii=False)
    
    def get_available_languages(self, video_url: str) -> List[str]:
        """Get list of available subtitle languages"""
        result = self.extract_subtitle_from_url(video_url)
        return result.get('available_languages', [])
    
    def get_subtitle_by_language(self, video_url: str, language_code: str) -> Optional[Dict]:
        """
        Get subtitle for specific language
        
        Args:
            video_url: TikTok video URL
            language_code: Language code (e.g., 'eng-US', 'vie-VN')
            
        Returns:
            Dict with subtitle content for specified language
        """
        result = self.extract_subtitle_from_url(video_url)
        
        if not result.get('success') or not result.get('all_subtitles'):
            return None
            
        return result['all_subtitles'].get(language_code)
    
    def export_all_languages(self, video_url: str, output_dir: str, format: str = 'srt'):
        """
        Export subtitles for all available languages
        
        Args:
            video_url: TikTok video URL
            output_dir: Directory to save files
            format: Export format (srt, vtt, txt, json)
        """
        result = self.extract_subtitle_from_url(video_url)
        
        if not result.get('success') or not result.get('all_subtitles'):
            print("[ERROR] No subtitles available")
            return
            
        video_id = result.get('video_id', 'unknown')
        
        for lang_code, sub_data in result['all_subtitles'].items():
            filename = f"{video_id}_{lang_code}.{format}"
            output_path = os.path.join(output_dir, filename)
            
            # Create subtitle data for this language
            lang_subtitle_data = {
                'subtitle_segments': sub_data['segments'],
                'subtitle_text': sub_data['content'],
                'language': lang_code,
                'video_id': video_id
            }
            
            self.save_subtitle_file(lang_subtitle_data, output_path, format)
            print(f"[SAVE] Saved {lang_code}: {output_path}")
    
    def save_subtitle_file(self, subtitle_data: Dict, output_path: str, format: str = 'srt'):
        """
        Lưu subtitle ra file
        
        Args:
            subtitle_data: Data từ extract_subtitle_from_url
            output_path: Đường dẫn file output
            format: Format file (srt, vtt, txt, json)
        """
        try:
            content = self.export_subtitle(subtitle_data, format)
            
            if content:
                os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
                
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                print(f"[SUCCESS] Subtitle saved to: {output_path}")
                return True
            
            else:
                print("[ERROR] No subtitle content to save")
                return False
        
        except Exception as e:
            print(f"[ERROR] Error saving subtitle: {e}")
            return False


# Demo usage
if __name__ == "__main__":
    extractor = SubtitleExtractor()
    
    # Test với URL
    test_url = "https://www.tiktok.com/@username/video/1234567890"
    result = extractor.extract_subtitle_from_url(test_url)
    
    print(json.dumps(result, indent=2, ensure_ascii=False))
