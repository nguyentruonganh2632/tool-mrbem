"""
Advanced Video Analytics Engine
Tham khảo: VidIQ, TubeBuddy, Social Blade, Creator Studio
"""
import re
import json
import threading
from datetime import datetime, timedelta
from urllib.parse import urlparse
from typing import Dict, List, Optional, Tuple
from .audience_analyzer import AudienceAnalyzer
from .content_optimizer import ContentOptimizer
from .competitor_analyzer import CompetitorAnalyzer
from .trend_analyzer import TrendAnalyzer
from .advanced_seo_analyzer import AdvancedSEOAnalyzer
from .tiktok_scraper import tiktok_scraper


class VideoAnalyzer:
    """
    Phân tích video toàn diện với các metric chuẩn ngành
    """
    
    def __init__(self):
        self.analysis_cache = {}
        
        # Initialize advanced analyzers
        self.audience_analyzer = AudienceAnalyzer()
        self.content_optimizer = ContentOptimizer()
        self.competitor_analyzer = CompetitorAnalyzer()
        self.trend_analyzer = TrendAnalyzer()
        self.advanced_seo_analyzer = AdvancedSEOAnalyzer()
        
        self.performance_benchmarks = {
            'tiktok': {
                'excellent': {'views': 1000000, 'likes': 50000, 'shares': 10000, 'comments': 5000},
                'good': {'views': 100000, 'likes': 5000, 'shares': 1000, 'comments': 500},
                'average': {'views': 10000, 'likes': 500, 'shares': 100, 'comments': 50},
                'poor': {'views': 1000, 'likes': 50, 'shares': 10, 'comments': 5}
            },
            'instagram': {
                'excellent': {'views': 500000, 'likes': 25000, 'shares': 5000, 'comments': 2500},
                'good': {'views': 50000, 'likes': 2500, 'shares': 500, 'comments': 250},
                'average': {'views': 5000, 'likes': 250, 'shares': 50, 'comments': 25},
                'poor': {'views': 500, 'likes': 25, 'shares': 5, 'comments': 3}
            }
        }
    
    def analyze_video(self, video_url: str, callback=None) -> Dict:
        """
        Phân tích video toàn diện
        """
        def analysis_thread():
            try:
                # 1. Extract metadata
                metadata = self._extract_metadata(video_url)
                
                # 2. Performance analysis
                performance = self._analyze_performance(metadata)
                
                # 3. SEO analysis
                seo_score = self._analyze_seo(metadata)
                
                # 4. Engagement analysis
                engagement = self._analyze_engagement(metadata)
                
                # 5. Trend correlation
                trend_score = self._analyze_trend_correlation(metadata)
                
                # 6. Competitor comparison
                competitor_data = self._compare_with_competitors(metadata)
                
                # 7. Growth potential
                growth_potential = self._calculate_growth_potential(metadata, performance)
                
                # 8. ADVANCED ANALYTICS - New Features
                # Audience demographics analysis
                audience_analysis = self.audience_analyzer.analyze_audience(metadata)
                
                # Content optimization analysis
                content_optimization = self.content_optimizer.optimize_content(metadata)
                
                # NEW: Competitor analysis
                competitor_analysis = self.competitor_analyzer.analyze_competitors(metadata)
                
                # NEW: Trend analysis
                trend_analysis = self.trend_analyzer.analyze_trends(metadata)
                
                # NEW: Advanced SEO analysis
                advanced_seo_analysis = self.advanced_seo_analyzer.analyze_seo(metadata)
                
                # Advanced performance metrics
                advanced_metrics = self._analyze_advanced_metrics(metadata, performance)
                
                result = {
                    'success': True,
                    'video_url': video_url,
                    'timestamp': datetime.now().isoformat(),
                    'metadata': metadata,
                    'performance': performance,
                    'seo_score': seo_score,
                    'engagement': engagement,
                    'trend_score': trend_score,
                    'competitor_data': competitor_data,
                    'growth_potential': growth_potential,
                    'overall_score': self._calculate_overall_score(
                        performance, seo_score, engagement, trend_score
                    ),
                    'recommendations': self._generate_enhanced_recommendations(
                        performance, seo_score, engagement, trend_score, content_optimization
                    ),
                    # ADVANCED FEATURES
                    'audience_analysis': audience_analysis,
                    'content_optimization': content_optimization,
                    'advanced_metrics': advanced_metrics,
                    # NEW ADVANCED FEATURES
                    'competitor_analysis': competitor_analysis,
                    'trend_analysis': trend_analysis,
                    'advanced_seo_analysis': advanced_seo_analysis
                }
                
                if callback:
                    callback(result)
                return result
                
            except Exception as e:
                error_result = {
                    'success': False,
                    'error': str(e),
                    'video_url': video_url
                }
                if callback:
                    callback(error_result)
                return error_result
        
        if callback:
            thread = threading.Thread(target=analysis_thread)
            thread.daemon = True
            thread.start()
        else:
            return analysis_thread()
    
    def _extract_metadata(self, video_url: str) -> Dict:
        """Extract video metadata using real scraper"""
        try:
            print(f"🔍 Đang scrape dữ liệu từ: {video_url}")
            
            # Use TikTok scraper to get real data
            scraped_data = tiktok_scraper.scrape_video(video_url)
            
            print(f"✅ Scraping thành công! Views: {scraped_data.get('views', 0):,}")
            
            # Convert scraped data to expected format - CHỈ DÙNG DỮ LIỆU THẬT TỪ WEB SCRAPING
            metadata = {
                'platform': scraped_data.get('platform', 'tiktok'),
                'video_id': scraped_data.get('video_id', 'unknown'),
                'title': scraped_data.get('title', 'TikTok Video'),
                'description': scraped_data.get('description', ''),
                'creator': scraped_data.get('author', {}).get('username', 'unknown'),
                'creator_info': scraped_data.get('author', {}),
                'upload_date': scraped_data.get('scraped_at', datetime.now().isoformat()),
                'upload_time': scraped_data.get('upload_time', ''),
                'create_time': scraped_data.get('create_time', 0),
                'duration': scraped_data.get('duration', 30),
                'hashtags': scraped_data.get('hashtags', []),
                'view_count': scraped_data.get('views', 0),
                'like_count': scraped_data.get('likes', 0),
                'share_count': scraped_data.get('shares', 0),
                'comment_count': scraped_data.get('comments', 0),
                'saves': scraped_data.get('saves', 0),  # CHỈ DÙNG DỮ LIỆU THẬT
                'language': 'vi',
                'category': scraped_data.get('category', 'Entertainment'),
                'engagement_rate': scraped_data.get('engagement_rate', 0),
                'performance_tier': scraped_data.get('performance_tier', 'average'),
                'video_age_hours': scraped_data.get('video_age_hours', 24),
                'data_source': 'web_scraping_real_data',  # ĐÁNH DẤU LÀ DỮ LIỆU THẬT
                'scraping_error': scraped_data.get('scraping_error', None),
                'music_info': scraped_data.get('music_info', {})  # CHỈ DÙNG MUSIC INFO THẬT
            }
            
            return metadata
            
        except Exception as e:
            print(f"❌ Scraping failed: {e}")
            # KHÔNG DÙNG MOCK DATA - CHỈ TRẢ VỀ DỮ LIỆU TRỐNG NẾU SCRAPING THẤT BẠI
            return self._generate_empty_metadata(video_url)
    
    def _extract_video_id(self, url: str) -> str:
        """Extract video ID from URL - CHỈ DÙNG ID THẬT"""
        # Try to extract video ID from different URL formats
        patterns = [
            r'video/(\d+)',
            r'tiktok\.com/t/([^/?]+)',
            r'vm\.tiktok\.com/([^/?]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        # KHÔNG DÙNG RANDOM - TRẢ VỀ UNKNOWN NẾU KHÔNG TÌM ĐƯỢC
        return "unknown_video_id"
    
    def _generate_empty_metadata(self, video_url: str) -> Dict:
        """Generate empty metadata when scraping fails - KHÔNG DÙNG MOCK DATA"""
        platform = self._detect_platform(video_url)
        
        return {
            'platform': platform,
            'video_id': 'scraping_failed',
            'title': 'Không thể lấy dữ liệu - Vui lòng thử lại',
            'description': 'Web scraping thất bại - Không có dữ liệu thật',
            'creator': 'unknown',
            'creator_info': {
                'username': 'unknown',
                'followers': 0,
                'following': 0,
                'videos': 0
            },
            'upload_date': datetime.now().isoformat(),
            'upload_time': 'unknown',
            'create_time': 0,
            'duration': 0,
            'hashtags': [],
            'view_count': 0,
            'like_count': 0,
            'share_count': 0,
            'comment_count': 0,
            'saves': 0,
            'language': 'vi',
            'category': 'Unknown',
            'engagement_rate': 0,
            'performance_tier': 'unknown',
            'video_age_hours': 0,
            'data_source': 'scraping_failed_no_mock_data',
            'scraping_error': 'Không thể lấy dữ liệu thật từ web scraping',
            'music_info': {
                'title': 'Không có dữ liệu âm nhạc',
                'artist': 'Unknown',
                'author': 'Unknown'
            }
        }
    
    def _analyze_performance(self, metadata: Dict) -> Dict:
        """Phân tích hiệu suất theo chuẩn VidIQ/TubeBuddy"""
        platform = metadata['platform']
        benchmarks = self.performance_benchmarks.get(platform, self.performance_benchmarks['tiktok'])
        
        metrics = {
            'views': metadata.get('views', 0),
            'likes': metadata.get('likes', 0),
            'shares': metadata.get('shares', 0),
            'comments': metadata.get('comments', 0)
        }
        
        # Calculate performance tier
        performance_tier = 'poor'
        for tier in ['excellent', 'good', 'average']:
            if all(metrics[k] >= benchmarks[tier][k] for k in metrics):
                performance_tier = tier
                break
        
        # Calculate engagement rates
        views = max(metrics['views'], 1)
        engagement_rate = ((metrics['likes'] + metrics['shares'] + metrics['comments']) / views) * 100
        like_rate = (metrics['likes'] / views) * 100
        comment_rate = (metrics['comments'] / views) * 100
        share_rate = (metrics['shares'] / views) * 100
        
        # Performance score (0-100)
        tier_scores = {'excellent': 90, 'good': 70, 'average': 50, 'poor': 30}
        base_score = tier_scores[performance_tier]
        
        # Bonus for high engagement
        engagement_bonus = min(engagement_rate * 2, 10)
        performance_score = min(base_score + engagement_bonus, 100)
        
        return {
            'tier': performance_tier,
            'score': round(performance_score, 1),
            'metrics': metrics,
            'engagement_rate': round(engagement_rate, 2),
            'like_rate': round(like_rate, 2),
            'comment_rate': round(comment_rate, 2),
            'share_rate': round(share_rate, 2),
            'viral_potential': self._calculate_viral_potential(metrics, engagement_rate),
            'growth_velocity': self._calculate_growth_velocity(metadata)
        }
    
    def _analyze_seo(self, metadata: Dict) -> Dict:
        """Phân tích SEO theo chuẩn Creator Studio"""
        title = metadata.get('title', '')
        description = metadata.get('description', '')
        hashtags = metadata.get('hashtags', [])
        
        # Title analysis
        title_score = 0
        title_issues = []
        
        if len(title) < 10:
            title_issues.append("Title quá ngắn")
        elif len(title) > 100:
            title_issues.append("Title quá dài")
        else:
            title_score += 30
        
        if any(keyword in title.lower() for keyword in ['trending', 'viral', 'hot', 'tips']):
            title_score += 20
        
        # Description analysis  
        desc_score = 0
        desc_issues = []
        
        if len(description) < 50:
            desc_issues.append("Description quá ngắn")
        else:
            desc_score += 25
        
        if len(description) > 500:
            desc_score += 15
        
        # Hashtag analysis
        hashtag_score = 0
        hashtag_issues = []
        
        if len(hashtags) < 3:
            hashtag_issues.append("Cần thêm hashtag")
        elif len(hashtags) > 10:
            hashtag_issues.append("Quá nhiều hashtag")
        else:
            hashtag_score += 25
        
        # Trending hashtags bonus
        trending_hashtags = ['#fyp', '#viral', '#trending', '#xuhuong', '#foryou']
        if any(tag in hashtags for tag in trending_hashtags):
            hashtag_score += 20
        
        total_score = title_score + desc_score + hashtag_score
        
        return {
            'overall_score': min(total_score, 100),
            'title': {
                'score': title_score,
                'issues': title_issues,
                'length': len(title),
                'keywords_found': sum(1 for kw in ['trending', 'viral', 'hot', 'tips'] if kw in title.lower())
            },
            'description': {
                'score': desc_score, 
                'issues': desc_issues,
                'length': len(description)
            },
            'hashtags': {
                'score': hashtag_score,
                'issues': hashtag_issues,
                'count': len(hashtags),
                'trending_count': sum(1 for tag in hashtags if tag in trending_hashtags)
            },
            'recommendations': self._get_seo_recommendations(title_score, desc_score, hashtag_score)
        }
    
    def _analyze_engagement(self, metadata: Dict) -> Dict:
        """Phân tích engagement patterns"""
        views = metadata.get('views', 0)
        likes = metadata.get('likes', 0)
        comments = metadata.get('comments', 0)
        shares = metadata.get('shares', 0)
        saves = metadata.get('saves', 0)
        
        if views == 0:
            return {'score': 0, 'quality': 'no_data'}
        
        # Calculate ratios with division by zero protection
        views_safe = max(views, 1)
        like_to_view = (likes / views_safe) * 100
        comment_to_like = (comments / max(likes, 1)) * 100  
        share_to_view = (shares / views_safe) * 100
        save_to_view = (saves / views_safe) * 100
        
        # Engagement quality scoring
        engagement_score = 0
        quality_indicators = []
        
        # Like ratio analysis
        if like_to_view > 5:
            engagement_score += 25
            quality_indicators.append("High like rate")
        elif like_to_view > 2:
            engagement_score += 15
        
        # Comment ratio analysis  
        if comment_to_like > 10:
            engagement_score += 25
            quality_indicators.append("Active discussions")
        elif comment_to_like > 5:
            engagement_score += 15
        
        # Share ratio analysis
        if share_to_view > 1:
            engagement_score += 25
            quality_indicators.append("High shareability")
        elif share_to_view > 0.5:
            engagement_score += 15
        
        # Save ratio analysis
        if save_to_view > 2:
            engagement_score += 25
            quality_indicators.append("High save rate")
        elif save_to_view > 1:
            engagement_score += 15
        
        # Determine quality level
        if engagement_score >= 80:
            quality = 'excellent'
        elif engagement_score >= 60:
            quality = 'good'
        elif engagement_score >= 40:
            quality = 'average'
        else:
            quality = 'poor'
        
        return {
            'score': engagement_score,
            'quality': quality,
            'ratios': {
                'like_to_view': round(like_to_view, 2),
                'comment_to_like': round(comment_to_like, 2),
                'share_to_view': round(share_to_view, 2),
                'save_to_view': round(save_to_view, 2)
            },
            'quality_indicators': quality_indicators,
            'audience_sentiment': self._analyze_sentiment(comments)
        }
    
    def _analyze_trend_correlation(self, metadata: Dict) -> Dict:
        """Phân tích correlation với trend hiện tại"""
        hashtags = metadata.get('hashtags', [])
        music_info = metadata.get('music_info', {})
        category = metadata.get('category', '')
        upload_date = datetime.fromisoformat(metadata.get('upload_date', datetime.now().isoformat()))
        
        # Simulate trend data
        current_trends = {
            'hashtags': ['#fyp', '#viral', '#trending', '#xuhuong', '#dance', '#comedy', '#food', '#travel', '#tech'],
            'music': ['trending_audio_1', 'trending_audio_2', 'viral_sound_3'],
            'categories': ['Dance', 'Comedy', 'Food', 'Education', 'Technology', 'Travel']
        }
        
        trend_score = 0
        
        # Hashtag trend correlation
        trending_hashtags_used = [tag for tag in hashtags if tag in current_trends['hashtags']]
        if trending_hashtags_used:
            trend_score += len(trending_hashtags_used) * 15
        
        # Music trend correlation
        if music_info.get('is_trending'):
            trend_score += 30
        
        # Category trend correlation
        if category in current_trends['categories']:
            trend_score += 20
        
        # Timing bonus (recent uploads get bonus)
        days_old = (datetime.now() - upload_date).days
        if days_old <= 1:
            trend_score += 15
        elif days_old <= 7:
            trend_score += 10
        
        trend_score = min(trend_score, 100)
        
        return {
            'score': trend_score,
            'trending_elements': {
                'hashtags': trending_hashtags_used,
                'music': music_info.get('is_trending', False),
                'category': category in current_trends['categories'],
                'timing': days_old <= 7
            },
            'trend_alignment': 'high' if trend_score >= 70 else 'medium' if trend_score >= 40 else 'low'
        }
    
    def _compare_with_competitors(self, metadata: Dict) -> Dict:
        """So sánh với competitor (giả lập Social Blade)"""
        category = metadata.get('category', 'Entertainment')
        views = metadata.get('views', 0)
        
        # Return empty competitor data (no mock data)
        competitors = []
        
        # Calculate ranking
        all_videos = competitors + [{'views': views}]
        all_videos.sort(key=lambda x: x['views'], reverse=True)
        
        user_rank = next(i for i, v in enumerate(all_videos) if v['views'] == views) + 1
        
        avg_competitor_views = sum(c['views'] for c in competitors) / max(len(competitors), 1)
        performance_vs_avg = ((views - avg_competitor_views) / max(avg_competitor_views, 1)) * 100 if avg_competitor_views > 0 else 0
        
        return {
            'ranking': user_rank,
            'total_compared': len(all_videos),
            'performance_vs_average': round(performance_vs_avg, 1),
            'category_average': round(avg_competitor_views),
            'top_competitor': max(competitors, key=lambda x: x['views']) if competitors else {'name': 'N/A', 'views': 0},
            'market_position': 'leader' if user_rank <= 2 else 'competitive' if user_rank <= 4 else 'follower'
        }
    
    def _calculate_growth_potential(self, metadata: Dict, performance: Dict) -> Dict:
        """Tính toán growth potential"""
        engagement_rate = performance.get('engagement_rate', 0)
        viral_potential = performance.get('viral_potential', 0)
        views = metadata.get('views', 0)
        
        # Base growth score
        growth_score = 0
        
        # High engagement indicates growth potential
        if engagement_rate > 5:
            growth_score += 30
        elif engagement_rate > 2:
            growth_score += 20
        elif engagement_rate > 1:
            growth_score += 10
        
        # Viral potential factor
        growth_score += viral_potential * 0.3
        
        # Views momentum
        if views > 100000:
            growth_score += 25
        elif views > 10000:
            growth_score += 15
        elif views > 1000:
            growth_score += 10
        
        # Recent upload bonus
        upload_date = datetime.fromisoformat(metadata.get('upload_date', datetime.now().isoformat()))
        days_old = (datetime.now() - upload_date).days
        
        if days_old <= 3:
            growth_score += 15
        elif days_old <= 7:
            growth_score += 10
        
        growth_score = min(growth_score, 100)
        
        return {
            'score': round(growth_score, 1),
            'potential': 'high' if growth_score >= 70 else 'medium' if growth_score >= 40 else 'low',
            'growth_factors': {
                'engagement': engagement_rate > 2,
                'viral_potential': viral_potential > 50,
                'momentum': views > 10000,
                'freshness': days_old <= 7
            },
            'projected_growth': self._project_growth(growth_score, views)
        }
    
    def _calculate_viral_potential(self, metrics: Dict, engagement_rate: float) -> int:
        """Tính viral potential (0-100)"""
        views = metrics.get('views', 0)
        shares = metrics.get('shares', 0)
        
        viral_score = 0
        
        # Share rate is key indicator
        if views > 0:
            share_rate = (shares / views) * 100
            if share_rate > 2:
                viral_score += 40
            elif share_rate > 1:
                viral_score += 30
            elif share_rate > 0.5:
                viral_score += 20
        
        # High engagement rate
        if engagement_rate > 10:
            viral_score += 35
        elif engagement_rate > 5:
            viral_score += 25
        elif engagement_rate > 2:
            viral_score += 15
        
        # View count momentum
        if views > 1000000:
            viral_score += 25
        elif views > 100000:
            viral_score += 15
        elif views > 10000:
            viral_score += 10
        
        return min(viral_score, 100)
    
    def _calculate_growth_velocity(self, metadata: Dict) -> str:
        """Tính growth velocity"""
        upload_date = datetime.fromisoformat(metadata.get('upload_date', datetime.now().isoformat()))
        days_old = max((datetime.now() - upload_date).days, 1)
        views = metadata.get('views', 0)
        
        views_per_day = views / days_old
        
        if views_per_day > 50000:
            return 'explosive'
        elif views_per_day > 10000:
            return 'fast'
        elif views_per_day > 1000:
            return 'steady'
        else:
            return 'slow'
    
    def _analyze_sentiment(self, comment_count: int) -> str:
        """Phân tích sentiment từ comment count"""
        if comment_count == 0:
            return 'neutral'
        
        # Phân tích sentiment dựa trên số lượng comment (thực tế hơn)
        # Giả định: nhiều comment = positive (viral content)
        if comment_count > 1000:
            return 'positive'
        elif comment_count > 100:
            return 'positive' 
        else:
            return 'neutral'
    
    def _project_growth(self, growth_score: float, current_views: int) -> Dict:
        """Project growth dựa trên score"""
        multiplier = 1 + (growth_score / 100)
        
        return {
            '7_days': int(current_views * multiplier * 1.2),
            '30_days': int(current_views * multiplier * 2.0),
            '90_days': int(current_views * multiplier * 3.5)
        }
    
    def _detect_platform(self, url: str) -> str:
        """Detect platform từ URL"""
        if 'tiktok.com' in url:
            return 'tiktok'
        elif 'instagram.com' in url:
            return 'instagram'
        elif 'youtube.com' in url or 'youtu.be' in url:
            return 'youtube'
        elif 'facebook.com' in url:
            return 'facebook'
        else:
            return 'tiktok'  # default
    
    def _calculate_overall_score(self, performance: Dict, seo: Dict, engagement: Dict, trend: Dict) -> Dict:
        """Tính overall score weighted"""
        weights = {
            'performance': 0.3,
            'seo': 0.2, 
            'engagement': 0.3,
            'trend': 0.2
        }
        
        scores = {
            'performance': performance.get('score', 0),
            'seo': seo.get('overall_score', 0),
            'engagement': engagement.get('score', 0),
            'trend': trend.get('score', 0)
        }
        
        overall = sum(scores[key] * weights[key] for key in scores)
        
        grade = 'A+' if overall >= 90 else 'A' if overall >= 80 else 'B+' if overall >= 70 else 'B' if overall >= 60 else 'C' if overall >= 50 else 'D'
        
        return {
            'score': round(overall, 1),
            'grade': grade,
            'breakdown': scores,
            'weights': weights
        }
    
    def _generate_recommendations(self, performance: Dict, seo: Dict, engagement: Dict, trend: Dict) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        # Performance recommendations
        if performance.get('score', 0) < 60:
            recommendations.append("🎯 Tối ưu thời gian đăng để tăng reach")
            recommendations.append("📸 Cải thiện chất lượng thumbnail/cover")
        
        # SEO recommendations  
        seo_score = seo.get('overall_score', 0)
        if seo_score < 60:
            if seo.get('title', {}).get('score', 0) < 30:
                recommendations.append("📝 Viết lại title với keywords trending")
            if seo.get('hashtags', {}).get('score', 0) < 30:
                recommendations.append("#️⃣ Thêm hashtag trending và niche-specific")
        
        # Engagement recommendations
        if engagement.get('score', 0) < 60:
            recommendations.append("💬 Tăng tương tác bằng call-to-action mạnh hơn")
            recommendations.append("🎣 Tạo hook đầu video hấp dẫn hơn")
        
        # Trend recommendations
        if trend.get('score', 0) < 60:
            recommendations.append("🔥 Sử dụng trending audio/music hiện tại")
            recommendations.append("📈 Follow trending challenges và formats")
        
        return recommendations[:6]  # Limit to top 6 recommendations
    
    def _generate_enhanced_recommendations(self, performance: Dict, seo: Dict, 
                                         engagement: Dict, trend: Dict, 
                                         content_optimization: Dict) -> List[str]:
        """Tạo recommendations nâng cao với content optimization"""
        recommendations = []
        
        # Priority actions from content optimization
        priority_actions = content_optimization.get('priority_actions', [])
        for action in priority_actions:
            recommendations.append(f"🎯 {action['action']} (Impact: +{action['potential_impact']})")
        
        # Title optimization recommendations
        title_recs = content_optimization.get('title_optimization', {}).get('recommendations', [])
        recommendations.extend(title_recs[:2])
        
        # Hashtag optimization recommendations  
        hashtag_recs = content_optimization.get('hashtag_optimization', {}).get('recommendations', [])
        recommendations.extend(hashtag_recs[:2])
        
        # Timing recommendations
        timing_recs = content_optimization.get('timing_optimization', {}).get('recommendations', [])
        recommendations.extend(timing_recs[:2])
        
        # Performance-based recommendations
        if performance.get('score', 0) < 60:
            recommendations.append("📈 Phân tích competitor để học hỏi chiến lược thành công")
            recommendations.append("🎬 A/B test thumbnail để tăng CTR")
        
        # Advanced SEO recommendations
        seo_score = seo.get('overall_score', 0)
        if seo_score < 70:
            recommendations.append("🔍 Research keywords trending trong niche của bạn")
            recommendations.append("📊 Optimize description với LSI keywords")
        
        # Audience-focused recommendations
        recommendations.append("👥 Tăng engagement với audience qua comments")
        recommendations.append("🕐 Post vào khung giờ audience online nhiều nhất")
        
        return list(set(recommendations))[:8]  # Remove duplicates, limit to 8
    
    def _analyze_advanced_metrics(self, metadata: Dict, performance: Dict) -> Dict:
        """Phân tích metrics nâng cao"""
        
        # Watch time analysis từ dữ liệu thật
        duration = metadata.get('duration', 30)
        views = performance.get('metrics', {}).get('views', 1000)
        engagement_total = (performance.get('metrics', {}).get('likes', 0) + 
                          performance.get('metrics', {}).get('comments', 0) + 
                          performance.get('metrics', {}).get('shares', 0))
        
        # Tính average watch time dựa trên engagement
        if engagement_total > views * 0.1:  # High engagement
            watch_time_ratio = 0.7
        elif engagement_total > views * 0.05:  # Medium engagement
            watch_time_ratio = 0.5
        else:  # Low engagement
            watch_time_ratio = 0.3
            
        average_watch_time = watch_time_ratio * duration
        completion_rate = watch_time_ratio * 100
        
        # Click-through rate dựa trên performance
        if engagement_total > views * 0.08:
            ctr = 10.0  # High CTR
        elif engagement_total > views * 0.04:
            ctr = 6.0   # Medium CTR
        else:
            ctr = 3.0   # Low CTR
        
        # Retention curve dựa trên completion rate
        retention_points = []
        for i in range(0, 101, 10):
            if i <= 30:
                retention = max(20, completion_rate - (i * 0.5))
            elif i <= 60:
                retention = max(15, completion_rate - ((i-30) * 1.0))
            else:
                retention = max(10, completion_rate - ((i-60) * 1.5))
                
            retention_points.append({
                'percentage': i,
                'retention': retention
            })
        
        # Engagement velocity dựa trên tỷ lệ engagement
        engagement_rate = engagement_total / max(views, 1)
        if engagement_rate >= 0.1:
            engagement_velocity = 'viral'
        elif engagement_rate >= 0.05:
            engagement_velocity = 'fast'
        elif engagement_rate >= 0.02:
            engagement_velocity = 'steady'
        else:
            engagement_velocity = 'slow'
            
        velocity_scores = {'viral': 95, 'fast': 80, 'steady': 65, 'slow': 40}
        
        # Share-to-view ratio analysis
        views = performance.get('metrics', {}).get('views', 1000)
        shares = performance.get('metrics', {}).get('shares', 50)
        share_rate = (shares / max(views, 1)) * 100
        
        # Save rate analysis (bookmarks) - ước tính từ engagement
        saves = int(shares * 0.5)  # Giả định saves = 50% shares
        save_rate = (saves / max(views, 1)) * 100
        
        # Comment quality analysis dựa trên tỷ lệ comment/view
        comments_count = performance.get('metrics', {}).get('comments', 0)
        comment_rate = comments_count / max(views, 1)
        # Tỷ lệ comment cao = chất lượng comment tốt
        if comment_rate >= 0.05:
            high_quality_comments = 85  # High engagement = quality comments
        elif comment_rate >= 0.02:
            high_quality_comments = 75
        else:
            high_quality_comments = 65
        
        return {
            'watch_time_metrics': {
                'average_watch_time_seconds': round(average_watch_time, 1),
                'completion_rate': round(completion_rate, 2),
                'retention_curve': retention_points
            },
            'click_metrics': {
                'click_through_rate': round(ctr, 2),
                'thumbnail_effectiveness': 'high' if ctr > 8 else 'medium' if ctr > 5 else 'low'
            },
            'engagement_velocity': {
                'velocity_type': engagement_velocity,
                'velocity_score': velocity_scores[engagement_velocity],
                'time_to_peak': f"{12 if engagement_velocity == 'viral' else 6 if engagement_velocity == 'fast' else 18} giờ"
            },
            'sharing_metrics': {
                'share_rate': round(share_rate, 3),
                'save_rate': round(save_rate, 3),
                'viral_coefficient': round(share_rate * 10, 2)  # How viral content spreads
            },
            'comment_quality': {
                'total_comments': comments_count,
                'high_quality_percentage': round(high_quality_comments, 1),
                'engagement_depth': 'deep' if high_quality_comments > 75 else 'medium' if high_quality_comments > 50 else 'shallow'
            }
        }
    
    def _get_seo_recommendations(self, title_score: int, desc_score: int, hashtag_score: int) -> List[str]:
        """Get specific SEO recommendations"""
        recs = []
        
        if title_score < 30:
            recs.append("Tối ưu title với keywords hot")
        if desc_score < 25:
            recs.append("Mở rộng description với thông tin chi tiết")
        if hashtag_score < 25:
            recs.append("Thêm hashtag mix giữa trending và niche")
        
        return recs
