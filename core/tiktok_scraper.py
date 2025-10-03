"""
TikTok Web Scraper - Real Data Extraction
Thu thập dữ liệu thật từ TikTok để phân tích
"""
import requests
import json
import re
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from urllib.parse import urlparse, parse_qs
import time
from bs4 import BeautifulSoup
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class TikTokScraper:
    """Scraper chuyên nghiệp cho TikTok"""
    
    def __init__(self):
        self.session = requests.Session()
        
        # User agents pool để tránh detection
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0',
        ]
        
        # Request headers
        self.headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
        }
        
        # Rate limiting
        self.last_request_time = 0
        self.min_delay = 2  # Minimum delay between requests
        
    def scrape_video(self, video_url: str) -> Dict:
        """Scrape video data từ TikTok URL"""
        try:
            # Clean URL
            clean_url = self._clean_tiktok_url(video_url)
            if not clean_url:
                return self._fallback_data(video_url, "Invalid TikTok URL")
            
            # Rate limiting
            self._wait_rate_limit()
            
            # Get video page
            video_data = self._scrape_video_page(clean_url)
            
            if not video_data:
                return self._fallback_data(video_url, "Failed to scrape video data")
            
            # Parse and structure data
            structured_data = self._parse_video_data(video_data, clean_url)
            
            return structured_data
            
        except Exception as e:
            print(f"Scraping error: {e}")
            return self._fallback_data(video_url, f"Scraping error: {str(e)}")
    
    def _clean_tiktok_url(self, url: str) -> Optional[str]:
        """Clean và validate TikTok URL"""
        # Remove tracking parameters
        if 'tiktok.com' not in url.lower():
            return None
            
        # Extract clean URL
        patterns = [
            r'https?://(?:www\.)?tiktok\.com/@[\w.-]+/video/(\d+)',
            r'https?://(?:vm|vt)\.tiktok\.com/([\w\d]+)',
            r'https?://(?:www\.)?tiktok\.com/t/([\w\d]+)/'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                if 'video/' in pattern:
                    # Keep original URL for video links - don't replace username
                    # Extract clean URL without tracking parameters
                    base_url = url.split('?')[0]  # Remove query parameters
                    return base_url
                else:
                    # Short URL - would need to follow redirect
                    return url
        
        return url if 'tiktok.com' in url else None
    
    def _wait_rate_limit(self):
        """Implement rate limiting"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.min_delay:
            sleep_time = self.min_delay - time_since_last + 1.0  # FIXED DELAY THAY VÌ RANDOM
            time.sleep(sleep_time)
        
        self.last_request_time = time.time()
    
    def _scrape_video_page(self, url: str) -> Optional[Dict]:
        """Scrape video page HTML and extract data"""
        try:
            # Use first user agent instead of random
            headers = self.headers.copy()
            headers['User-Agent'] = self.user_agents[0]  # DÙNG USER AGENT ĐẦU TIÊN THAY VÌ RANDOM
            
            # Make request
            response = self.session.get(url, headers=headers, timeout=15, verify=False)
            
            if response.status_code != 200:
                print(f"HTTP {response.status_code} for {url}")
                return None
            
            # Parse HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract JSON data from script tags
            video_data = self._extract_json_data(soup, response.text)
            
            return video_data
            
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
        except Exception as e:
            print(f"Parsing failed: {e}")
            return None
    
    def _extract_json_data(self, soup: BeautifulSoup, html_text: str) -> Dict:
        """Extract video data from page HTML"""
        video_data = {}
        
        # Method 1: Extract from script tag containing __UNIVERSAL_DATA_FOR_REHYDRATION__
        script_tags = soup.find_all('script')
        
        for script in script_tags:
            if script.string and '__UNIVERSAL_DATA_FOR_REHYDRATION__' in script.string:
                try:
                    # Extract JSON from script
                    json_match = re.search(r'__UNIVERSAL_DATA_FOR_REHYDRATION__\s*=\s*({.*?});', script.string)
                    if json_match:
                        json_data = json.loads(json_match.group(1))
                        video_data = self._parse_universal_data(json_data)
                        break
                except:
                    continue
        
        # Method 2: Extract from __DEFAULT_SCOPE__ 
        if not video_data:
            for script in script_tags:
                if script.string and '__DEFAULT_SCOPE__' in script.string:
                    try:
                        # Updated regex pattern for new TikTok JSON structure
                        json_match = re.search(r'(\{"__DEFAULT_SCOPE__":.*?\})\s*(?:;|\n|$)', script.string, re.DOTALL)
                        if json_match:
                            json_data = json.loads(json_match.group(1))
                            video_data = self._parse_default_scope(json_data.get('__DEFAULT_SCOPE__', {}))
                            break
                    except Exception as e:
                        continue
        
        # Method 3: Fallback - extract basic info from meta tags
        if not video_data:
            video_data = self._extract_meta_data(soup)
        
        return video_data
    
    def _parse_universal_data(self, json_data: Dict) -> Dict:
        """Parse data from __UNIVERSAL_DATA_FOR_REHYDRATION__"""
        try:
            # Navigate through nested structure
            default_data = json_data.get('__DEFAULT_SCOPE__', {})
            webapp_data = default_data.get('webapp.video-detail', {})
            item_info = webapp_data.get('itemInfo', {})
            item_struct = item_info.get('itemStruct', {})
            
            # Extract video stats
            stats = item_struct.get('stats', {})
            author = item_struct.get('author', {})
            
            return {
                'title': item_struct.get('desc', ''),
                'author': {
                    'username': author.get('uniqueId', ''),
                    'nickname': author.get('nickname', ''),
                    'followers': author.get('followerCount', 0),
                    'following': author.get('followingCount', 0),
                    'videos': author.get('videoCount', 0)
                },
                'stats': {
                    'views': stats.get('playCount', 0),
                    'likes': stats.get('diggCount', 0),
                    'shares': stats.get('shareCount', 0),
                    'comments': stats.get('commentCount', 0)
                },
                'video_info': {
                    'duration': item_struct.get('video', {}).get('duration', 0),
                    'create_time': item_struct.get('createTime', 0)
                },
                'hashtags': self._extract_hashtags(item_struct.get('desc', ''))
            }
            
        except Exception as e:
            print(f"Error parsing universal data: {e}")
            return {}
    
    def _parse_default_scope(self, json_data: Dict) -> Dict:
        """Parse data from __DEFAULT_SCOPE__"""
        try:
            # Navigate through nested structure
            video_detail = json_data.get('webapp.video-detail', {})
            item_info = video_detail.get('itemInfo', {})
            item_struct = item_info.get('itemStruct', {})
            
            if not item_struct:
                return {}
            
            # Extract video stats
            stats = item_struct.get('stats', {})
            author = item_struct.get('author', {})
            video_info = item_struct.get('video', {})
            
            # Extract hashtags from description
            desc = item_struct.get('desc', '')
            hashtags = self._extract_hashtags(desc)
            
            return {
                'title': desc,
                'description': desc,
                'hashtags': hashtags,
                'author': {
                    'username': author.get('uniqueId', ''),
                    'nickname': author.get('nickname', ''),
                    'followers': author.get('followerCount', 0),
                    'following': author.get('followingCount', 0),
                    'videos': author.get('videoCount', 0)
                },
                'stats': {
                    'views': int(stats.get('playCount', 0)),
                    'likes': int(stats.get('diggCount', 0)),
                    'shares': int(stats.get('shareCount', 0)),
                    'comments': int(stats.get('commentCount', 0)),
                    'saves': int(stats.get('collectCount', 0)) if stats.get('collectCount') else 0
                },
                'video_info': {
                    'duration': video_info.get('duration', 30),
                    'create_time': item_struct.get('createTime', 0)
                }
            }
        except Exception as e:
            print(f"Parse default scope error: {e}")
            return {}
    
    def _extract_meta_data(self, soup: BeautifulSoup) -> Dict:
        """Fallback: extract basic data from meta tags"""
        meta_data = {}
        
        # Extract title
        title_tag = soup.find('title')
        if title_tag:
            meta_data['title'] = title_tag.get_text().strip()
        
        # Extract meta properties
        meta_tags = soup.find_all('meta', property=True)
        
        for meta in meta_tags:
            property_name = meta.get('property', '')
            content = meta.get('content', '')
            
            if 'og:title' in property_name:
                meta_data['title'] = content
            elif 'og:description' in property_name:
                meta_data['description'] = content
            elif 'og:video' in property_name:
                meta_data['video_url'] = content
        
        return meta_data
    
    def _extract_hashtags(self, description: str) -> List[str]:
        """Extract hashtags from description"""
        hashtag_pattern = r'#[\w\u00c0-\u024f\u1e00-\u1eff]+'
        hashtags = re.findall(hashtag_pattern, description)
        return [tag.lower() for tag in hashtags]
    
    def _parse_video_data(self, raw_data: Dict, url: str) -> Dict:
        """Structure raw data into standard format"""
        
        # Get current timestamp
        current_time = datetime.now()
        
        # Calculate video age
        create_time = raw_data.get('video_info', {}).get('create_time', 0)
        if create_time:
            try:
                created_date = datetime.fromtimestamp(create_time)
                video_age_hours = (current_time - created_date).total_seconds() / 3600
            except:
                video_age_hours = 0  # KHÔNG DÙNG RANDOM - TRẢ VỀ 0 NẾU KHÔNG BIẾT
        else:
            video_age_hours = 0  # KHÔNG DÙNG RANDOM - TRẢ VỀ 0 NẾU KHÔNG BIẾT
        
        # Structure data
        structured = {
            'url': url,
            'title': raw_data.get('title', 'TikTok Video'),
            'description': raw_data.get('title', ''),
            'hashtags': raw_data.get('hashtags', []),
            'platform': 'tiktok',
            'category': self._guess_category(raw_data.get('title', '') + ' ' + ' '.join(raw_data.get('hashtags', []))),
            
            # Author info
            'author': raw_data.get('author', {}),
            
            # Video metrics
            'views': raw_data.get('stats', {}).get('views', 0),
            'likes': raw_data.get('stats', {}).get('likes', 0),
            'shares': raw_data.get('stats', {}).get('shares', 0),
            'comments': raw_data.get('stats', {}).get('comments', 0),
            
            # Video properties
            'duration': raw_data.get('video_info', {}).get('duration', 30),
            'created_time': create_time,
            'video_age_hours': video_age_hours,
            
            # Calculated metrics
            'engagement_rate': self._calculate_engagement_rate(raw_data.get('stats', {})),
            'performance_tier': self._calculate_performance_tier(raw_data.get('stats', {})),
            
            # Timestamp
            'scraped_at': current_time.isoformat(),
            'data_source': 'tiktok_scraper'
        }
        
        return structured
    
    def _calculate_engagement_rate(self, stats: Dict) -> float:
        """Calculate engagement rate from stats"""
        views = stats.get('views', 1)
        likes = stats.get('likes', 0)
        shares = stats.get('shares', 0)
        comments = stats.get('comments', 0)
        
        if views == 0:
            return 0.0
        
        total_engagement = likes + shares + comments
        engagement_rate = (total_engagement / max(views, 1)) * 100
        
        return round(engagement_rate, 2)
    
    def _calculate_performance_tier(self, stats: Dict) -> str:
        """Calculate performance tier based on views"""
        views = stats.get('views', 0)
        
        if views >= 1000000:
            return 'excellent'
        elif views >= 100000:
            return 'good'  
        elif views >= 10000:
            return 'average'
        else:
            return 'poor'
    
    def _guess_category(self, text: str) -> str:
        """Guess content category from title and hashtags"""
        text_lower = text.lower()
        
        categories = {
            'Gaming': ['game', 'gaming', 'gamer', 'play', 'stream', 'esport'],
            'Comedy': ['funny', 'hài', 'hước', 'vui', 'comedy', 'joke', 'lol'],
            'Dance': ['dance', 'nhảy', 'choreography', 'dancing', 'moves'],
            'Food': ['food', 'cooking', 'recipe', 'ăn', 'nấu', 'món', 'đồ ăn'],
            'Education': ['learn', 'tip', 'how to', 'tutorial', 'guide', 'học'],
            'Beauty': ['makeup', 'beauty', 'skincare', 'làm đẹp', 'cosmetics'],
            'Fashion': ['fashion', 'outfit', 'style', 'thời trang', 'áo'],
            'Technology': ['tech', 'technology', 'công nghệ', 'ai', 'phone'],
            'Travel': ['travel', 'trip', 'du lịch', 'vacation', 'explore'],
            'Lifestyle': ['life', 'lifestyle', 'daily', 'cuộc sống', 'routine']
        }
        
        for category, keywords in categories.items():
            if any(keyword in text_lower for keyword in keywords):
                return category
        
        return 'Entertainment'
    
    def _fallback_data(self, url: str, error_reason: str) -> Dict:
        """Return EMPTY data when scraping fails - KHÔNG DÙNG MOCK DATA"""
        current_time = datetime.now()
        
        # CHỈ TRẢ VỀ DỮ LIỆU TRỐNG - KHÔNG FAKE DATA
        return {
            'url': url,
            'title': 'Không thể lấy dữ liệu từ Web Scraping',
            'description': 'Web Scraping thất bại - Vui lòng thử lại',
            'hashtags': [],
            'platform': 'tiktok',
            'category': 'Unknown',
            
            'author': {
                'username': 'scraping_failed',
                'nickname': 'Scraping Failed',
                'followers': 0,
                'following': 0,
                'videos': 0
            },
            
            'views': 0,
            'likes': 0,
            'shares': 0,
            'comments': 0,
            
            'duration': 0,
            'created_time': int(current_time.timestamp()),
            'video_age_hours': 0,
            
            'engagement_rate': 0,
            'performance_tier': 'scraping_failed',
            
            'scraped_at': current_time.isoformat(),
            'data_source': 'scraping_failed_no_mock_data',
            'scraping_error': error_reason
        }


# Singleton instance
tiktok_scraper = TikTokScraper()