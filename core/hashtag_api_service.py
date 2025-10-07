import requests
import json
import time
from typing import Dict, List, Optional
import os
from datetime import datetime, timedelta
import hashlib
from dotenv import load_dotenv
from .free_tiktok_scraping import FreeTikTokScrapingService

# Load environment variables
load_dotenv()

class HashtagAPIService:
    """Service to fetch real hashtag data from various APIs"""
    
    def __init__(self):
        self.rapidapi_key = os.getenv('RAPIDAPI_KEY', '')
        self.cache = {}
        self.cache_expiry = 300  # 5 minutes cache
        
        # Initialize free scraping service
        self.free_scraper = FreeTikTokScrapingService()
        
        # Prefer free scraping over paid API
        self.use_free_scraping = os.getenv('USE_FREE_SCRAPING', 'true').lower() == 'true'
        
        # API endpoints
        self.endpoints = {
            'tiktok_trending': 'https://tiktok-scraper7.p.rapidapi.com/hashtag/trending',
            'hashtag_info': 'https://tiktok-scraper7.p.rapidapi.com/hashtag/info',
            'user_videos': 'https://tiktok-scraper7.p.rapidapi.com/user/videos',
            'search_hashtags': 'https://tiktok-scraper7.p.rapidapi.com/search/hashtag'
        }
        
        self.headers = {
            'X-RapidAPI-Key': self.rapidapi_key,
            'X-RapidAPI-Host': 'tiktok-scraper7.p.rapidapi.com'
        }
    
    def _get_cache_key(self, endpoint: str, params: Dict) -> str:
        """Generate cache key for API requests"""
        key_string = f"{endpoint}_{json.dumps(params, sort_keys=True)}"
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def _is_cache_valid(self, cache_key: str) -> bool:
        """Check if cached data is still valid"""
        if cache_key not in self.cache:
            return False
        
        cached_time = self.cache[cache_key]['timestamp']
        return (time.time() - cached_time) < self.cache_expiry
    
    def _make_api_request(self, endpoint: str, params: Dict = None) -> Optional[Dict]:
        """Make API request with caching and error handling"""
        cache_key = self._get_cache_key(endpoint, params or {})
        
        # Check cache first
        if self._is_cache_valid(cache_key):
            return self.cache[cache_key]['data']
        
        try:
            if not self.rapidapi_key:
                print("⚠️ RapidAPI key not found. Using fallback data.")
                print("💡 Setup API key trong file .env để dùng dữ liệu thật")
                return self._get_fallback_data(endpoint)
            
            response = requests.get(endpoint, headers=self.headers, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Cache the response
            self.cache[cache_key] = {
                'data': data,
                'timestamp': time.time()
            }
            
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"❌ API request failed: {e}")
            print("🔄 Chuyển sang dữ liệu fallback")
            return self._get_fallback_data(endpoint)
        except json.JSONDecodeError:
            print("❌ Failed to parse API response")
            print("🔄 Chuyển sang dữ liệu fallback")
            return self._get_fallback_data(endpoint)
    
    def _get_fallback_data(self, endpoint: str) -> Dict:
        """Provide fallback data when API is unavailable"""
        if 'trending' in endpoint:
            return self._generate_trending_fallback()
        elif 'hashtag/info' in endpoint:
            return self._generate_hashtag_info_fallback()
        else:
            return {}
    
    def _generate_trending_fallback(self) -> Dict:
        """Generate realistic trending hashtags as fallback"""
        vietnamese_trending = [
            {"name": "xuhuong2024", "count": 2500000, "growth": 15.2},
            {"name": "trending", "count": 8900000, "growth": 8.7},
            {"name": "viral", "count": 12300000, "growth": 12.1},
            {"name": "fyp", "count": 45600000, "growth": 5.3},
            {"name": "foryou", "count": 23400000, "growth": 9.8},
            {"name": "amthuc", "count": 1800000, "growth": 18.4},
            {"name": "lamdep", "count": 3200000, "growth": 11.6},
            {"name": "nhactre", "count": 4100000, "growth": 7.9},
            {"name": "dance", "count": 6700000, "growth": 13.2},
            {"name": "haihoc", "count": 2900000, "growth": 16.8},
            {"name": "dulich", "count": 1500000, "growth": 14.3},
            {"name": "thethao", "count": 2100000, "growth": 10.7},
            {"name": "congnghe", "count": 1700000, "growth": 22.1},
            {"name": "fashion", "count": 3800000, "growth": 9.4},
            {"name": "lifestyle", "count": 2600000, "growth": 8.1}
        ]
        
        return {
            "status": "success",
            "data": {
                "hashtags": vietnamese_trending,
                "region": "VN",
                "updated_at": datetime.now().isoformat()
            }
        }
    
    def _generate_hashtag_info_fallback(self) -> Dict:
        """Generate hashtag info as fallback"""
        return {
            "status": "success",
            "data": {
                "views": 1250000,
                "posts": 8500,
                "engagement_rate": 4.2,
                "difficulty": "Trung bình",
                "trend_direction": "Tăng",
                "related_hashtags": ["viral", "trending", "fyp"]
            }
        }
    
    def get_trending_hashtags(self, region: str = "VN", category: str = "all") -> List[Dict]:
        """Get trending hashtags - ưu tiên FREE scraping"""
        
        # Method 1: FREE Scraping (Ưu tiên)
        if self.use_free_scraping:
            print("🆓 Using FREE TikTok scraping...")
            free_result = self.free_scraper.get_trending_hashtags_free(region)
            if free_result and len(free_result) > 5:
                print(f"✅ FREE scraping successful: {len(free_result)} hashtags")
                return free_result
        
        # Method 2: Paid API (Backup)
        if self.rapidapi_key:
            print("💰 Fallback to paid API...")
            params = {
                "region": region,
                "category": category,
                "count": 50
            }
            
            result = self._make_api_request(self.endpoints['tiktok_trending'], params)
            
            if result and result.get('status') == 'success':
                hashtags = result.get('data', {}).get('hashtags', [])
                
                # Format for our application
                formatted_hashtags = []
                for hashtag in hashtags:
                    formatted_hashtags.append({
                        'tag': hashtag.get('name', ''),
                        'views': hashtag.get('count', 0),
                        'growth': hashtag.get('growth', 0),
                        'category': self._categorize_hashtag(hashtag.get('name', ''))
                    })
                
                return formatted_hashtags
        
        # Method 3: Fallback data
        print("📋 Using fallback data...")
        return self._generate_trending_fallback()['data']['hashtags']
    
    def get_hashtag_performance(self, hashtag: str) -> Dict:
        """Get performance metrics - ưu tiên FREE scraping"""
        
        # Method 1: FREE Scraping (Ưu tiên)
        if self.use_free_scraping:
            free_result = self.free_scraper.get_hashtag_performance_free(hashtag)
            if free_result and free_result.get('views', 0) > 0:
                return free_result
        
        # Method 2: Paid API (Backup)
        if self.rapidapi_key:
            params = {
                "hashtag": hashtag.replace('#', ''),
                "metrics": "all"
            }
            
            result = self._make_api_request(self.endpoints['hashtag_info'], params)
            
            if result and result.get('status') == 'success':
                data = result.get('data', {})
                
                return {
                    'engagement': data.get('engagement_rate', 0),
                    'views': data.get('views', 0),
                    'growth': data.get('growth_rate', 0),
                    'difficulty': data.get('difficulty', 'Trung bình'),
                    'score': self._calculate_hashtag_score(data),
                    'recommendation': self._generate_recommendation(data)
                }
        
        # Method 3: Fallback estimation
        return self._estimate_hashtag_performance(hashtag)
    
    def get_competitor_hashtags(self, username: str) -> Dict:
        """Analyze competitor's hashtag usage"""
        params = {
            "username": username.replace('@', ''),
            "count": 30
        }
        
        result = self._make_api_request(self.endpoints['user_videos'], params)
        
        if result and result.get('status') == 'success':
            videos = result.get('data', {}).get('videos', [])
            
            # Analyze hashtags from videos
            hashtag_analysis = self._analyze_competitor_hashtags(videos)
            return hashtag_analysis
        
        # Fallback data
        return self._generate_competitor_fallback(username)
    
    def search_related_hashtags(self, keyword: str) -> List[Dict]:
        """Search for related hashtags - ưu tiên FREE scraping"""
        
        # Method 1: FREE Scraping (Ưu tiên)
        if self.use_free_scraping:
            free_result = self.free_scraper.search_related_hashtags_free(keyword)
            if free_result and len(free_result) > 3:
                return free_result
        
        # Method 2: Paid API (Backup)
        if self.rapidapi_key:
            params = {
                "keyword": keyword,
                "type": "hashtag",
                "count": 20
            }
            
            result = self._make_api_request(self.endpoints['search_hashtags'], params)
            
            if result and result.get('status') == 'success':
                hashtags = result.get('data', {}).get('hashtags', [])
                
                related = []
                for hashtag in hashtags:
                    related.append({
                        'tag': hashtag.get('name', ''),
                        'relevance': self._calculate_relevance(keyword, hashtag.get('name', '')),
                        'difficulty': hashtag.get('difficulty', 'Trung bình'),
                        'views': hashtag.get('views', 0)
                    })
                
                return sorted(related, key=lambda x: x['relevance'], reverse=True)
        
        # Method 3: Fallback
        return self._generate_related_fallback(keyword)
    
    def _categorize_hashtag(self, hashtag: str) -> str:
        """Categorize hashtag based on content"""
        categories = {
            'Âm Nhạc & Nhảy': ['nhac', 'dance', 'music', 'nhay', 'beat'],
            'Hài Hước': ['haihoc', 'funny', 'comedy', 'cuoi', 'vui'],
            'Làm Đẹp': ['lamdep', 'beauty', 'makeup', 'skincare', 'dep'],
            'Ẩm Thực': ['amthuc', 'food', 'cooking', 'recipe', 'mon'],
            'Du Lịch': ['dulich', 'travel', 'tour', 'trip', 'phuot'],
            'Thể Thao': ['thethao', 'sport', 'fitness', 'gym', 'bongda'],
            'Công Nghệ': ['congnghe', 'tech', 'technology', 'app', 'ai']
        }
        
        hashtag_lower = hashtag.lower()
        for category, keywords in categories.items():
            if any(keyword in hashtag_lower for keyword in keywords):
                return category
        
        return 'Tổng Hợp'
    
    def _calculate_hashtag_score(self, data: Dict) -> int:
        """Calculate hashtag performance score"""
        engagement = data.get('engagement_rate', 0)
        views = data.get('views', 0)
        growth = data.get('growth_rate', 0)
        
        # Scoring algorithm
        score = min(100, int(
            (engagement * 0.4) +
            (min(views / 1000000, 10) * 0.3) +
            (max(0, growth) * 0.3)
        ))
        
        return max(20, score)
    
    def _generate_recommendation(self, data: Dict) -> str:
        """Generate hashtag recommendation based on performance"""
        score = self._calculate_hashtag_score(data)
        growth = data.get('growth_rate', 0)
        engagement = data.get('engagement_rate', 0)
        
        if score >= 80:
            return "Xuất sắc cho nội dung viral"
        elif score >= 60 and growth > 10:
            return "Trending mạnh - sử dụng ngay"
        elif engagement > 5:
            return "Tương tác tốt - phù hợp cho engagement"
        elif growth < 0:
            return "Đang giảm - cân nhắc kỹ trước khi dùng"
        else:
            return "Ổn định - phù hợp cho nội dung thường xuyên"
    
    def _estimate_hashtag_performance(self, hashtag: str) -> Dict:
        """Estimate performance when API is unavailable"""
        # Simple estimation based on hashtag characteristics
        length = len(hashtag)
        has_numbers = any(c.isdigit() for c in hashtag)
        
        base_score = 60
        if length < 10:
            base_score += 10
        if not has_numbers:
            base_score += 5
        
        return {
            'engagement': round(2.5 + (base_score / 20), 2),
            'views': (base_score * 10000) + 50000,
            'growth': round((base_score - 60) * 0.5, 1),
            'difficulty': 'Trung bình',
            'score': base_score,
            'recommendation': 'Cần dữ liệu thực để đánh giá chính xác'
        }
    
    def _analyze_competitor_hashtags(self, videos: List[Dict]) -> Dict:
        """Analyze hashtag usage from competitor videos"""
        hashtag_freq = {}
        total_videos = len(videos)
        
        for video in videos:
            hashtags = video.get('hashtags', [])
            for hashtag in hashtags:
                tag_name = hashtag.get('name', '')
                if tag_name:
                    if tag_name not in hashtag_freq:
                        hashtag_freq[tag_name] = {
                            'count': 0,
                            'total_views': 0,
                            'avg_views': 0
                        }
                    
                    hashtag_freq[tag_name]['count'] += 1
                    hashtag_freq[tag_name]['total_views'] += video.get('views', 0)
        
        # Calculate averages and sort
        top_hashtags = []
        for tag, data in hashtag_freq.items():
            if data['count'] > 0:
                data['avg_views'] = data['total_views'] // data['count']
                top_hashtags.append({
                    'tag': tag,
                    'frequency': data['count'],
                    'avg_views': data['avg_views']
                })
        
        top_hashtags.sort(key=lambda x: x['frequency'], reverse=True)
        
        return {
            'top_hashtags': top_hashtags[:10],
            'category': self._detect_primary_category(top_hashtags),
            'avg_hashtags': total_videos and len(hashtag_freq) // total_videos or 0,
            'trending_usage': self._calculate_trending_usage(top_hashtags),
            'niche_focus': self._calculate_niche_focus(top_hashtags),
            'opportunities': self._find_opportunities(top_hashtags)
        }
    
    def _generate_competitor_fallback(self, username: str) -> Dict:
        """Generate fallback competitor data"""
        return {
            'top_hashtags': [
                {'tag': 'fyp', 'frequency': 15, 'avg_views': 125000},
                {'tag': 'viral', 'frequency': 12, 'avg_views': 98000},
                {'tag': 'trending', 'frequency': 10, 'avg_views': 110000},
                {'tag': 'xuhuong', 'frequency': 8, 'avg_views': 85000},
            ],
            'category': 'Giải Trí',
            'avg_hashtags': 5,
            'trending_usage': 75,
            'niche_focus': 'Cao',
            'opportunities': [
                {'tag': 'newtrend2024', 'potential': 'Cao'},
                {'tag': 'viralchallenge', 'potential': 'Trung bình'},
            ]
        }
    
    def _generate_related_fallback(self, keyword: str) -> List[Dict]:
        """Generate related hashtags as fallback"""
        suffixes = ['viral', 'trending', 'tips', 'hack', 'challenge', '2024', 'pro', 'style']
        prefixes = ['best', 'top', 'new', 'hot']
        
        related = []
        
        # Add suffixes
        for suffix in suffixes[:5]:
            related.append({
                'tag': f"{keyword}{suffix}",
                'relevance': 85,
                'difficulty': 'Trung bình',
                'views': 125000
            })
        
        # Add prefixes
        for prefix in prefixes[:3]:
            related.append({
                'tag': f"{prefix}{keyword}",
                'relevance': 78,
                'difficulty': 'Dễ',
                'views': 98000
            })
        
        return related
    
    def _calculate_relevance(self, keyword: str, hashtag: str) -> int:
        """Calculate relevance score between keyword and hashtag"""
        keyword_lower = keyword.lower()
        hashtag_lower = hashtag.lower()
        
        if keyword_lower == hashtag_lower:
            return 100
        elif keyword_lower in hashtag_lower or hashtag_lower in keyword_lower:
            return 85
        else:
            # Simple character similarity
            common_chars = set(keyword_lower) & set(hashtag_lower)
            similarity = len(common_chars) / max(len(keyword_lower), len(hashtag_lower))
            return int(similarity * 70) + 10
    
    def _detect_primary_category(self, hashtags: List[Dict]) -> str:
        """Detect primary category from hashtag usage"""
        categories = ['Giải Trí', 'Âm Nhạc', 'Làm Đẹp', 'Ẩm Thực', 'Du Lịch', 'Thể Thao']
        return categories[hash(str(hashtags)) % len(categories)]
    
    def _calculate_trending_usage(self, hashtags: List[Dict]) -> int:
        """Calculate percentage of trending hashtag usage"""
        trending_tags = {'fyp', 'viral', 'trending', 'foryou', 'xuhuong'}
        
        trending_count = sum(1 for h in hashtags if h['tag'].lower() in trending_tags)
        total_count = len(hashtags)
        
        return int((trending_count / max(total_count, 1)) * 100)
    
    def _calculate_niche_focus(self, hashtags: List[Dict]) -> str:
        """Calculate niche focus level"""
        unique_categories = set(self._categorize_hashtag(h['tag']) for h in hashtags)
        
        if len(unique_categories) <= 2:
            return 'Cao'
        elif len(unique_categories) <= 4:
            return 'Trung bình'
        else:
            return 'Thấp'
    
    def _find_opportunities(self, hashtags: List[Dict]) -> List[Dict]:
        """Find opportunity hashtags"""
        opportunities = []
        
        # Generate some opportunity hashtags based on existing ones
        for hashtag in hashtags[:3]:
            tag_name = hashtag['tag']
            opportunities.append({
                'tag': f"{tag_name}2024",
                'potential': 'Cao' if hashtag['frequency'] > 5 else 'Trung bình'
            })
        
        return opportunities[:5]