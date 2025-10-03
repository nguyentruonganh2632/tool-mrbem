"""
Phân Tích Đối Thủ Cạnh Tranh - Web Scraping Data
Phân tích đối thủ dựa trên dữ liệu thật từ Web Scraping
"""
from typing import Dict, List
from datetime import datetime, timedelta


class CompetitorAnalyzer:
    """Phân tích đối thủ cạnh tranh từ dữ liệu Web Scraping"""
    
    def __init__(self):
        pass
    
    def analyze_competitors(self, video_data: Dict) -> Dict:
        """Phân tích đối thủ từ dữ liệu Web Scraping"""
        
        # Phân tích performance của video hiện tại
        current_performance = self._analyze_current_performance(video_data)
        
        # Benchmarking với các mức độ performance
        benchmark_analysis = self._benchmark_performance(video_data)
        
        # Phân tích gap và cơ hội
        opportunity_analysis = self._analyze_opportunities(video_data)
        
        # Đưa ra chiến lược cạnh tranh
        competitive_strategy = self._generate_competitive_strategy(video_data)
        
        # Market insights
        market_insights = self._generate_market_insights(video_data)
        
        return {
            'current_performance': current_performance,
            'benchmark_analysis': benchmark_analysis,
            'opportunity_analysis': opportunity_analysis,
            'competitive_strategy': competitive_strategy,
            'market_insights': market_insights,
            'competitive_score': self._calculate_competitive_score(video_data)
        }
    
    def _analyze_current_performance(self, video_data: Dict) -> Dict:
        """Phân tích performance hiện tại của video"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        # Tính các metrics cạnh tranh
        engagement_rate = ((likes + shares + comments) / max(views, 1)) * 100 if views > 0 else 0
        viral_potential = (shares / max(views, 1)) * 10000 if views > 0 else 0
        community_strength = (comments / max(views, 1)) * 1000 if views > 0 else 0
        
        # Xác định tier cạnh tranh
        if views >= 1000000:
            competitive_tier = "🏆 Top Tier (Viral Creator)"
        elif views >= 100000:
            competitive_tier = "🥇 High Tier (Influencer)"
        elif views >= 10000:
            competitive_tier = "🥈 Mid Tier (Rising Creator)"
        elif views >= 1000:
            competitive_tier = "🥉 Entry Tier (New Creator)"
        else:
            competitive_tier = "🔰 Beginner Tier"
        
        return {
            'competitive_tier': competitive_tier,
            'performance_metrics': {
                'Lượt xem': f"{views:,}",
                'Tỷ lệ tương tác': f"{engagement_rate:.2f}%",
                'Tiềm năng viral': f"{viral_potential:.2f}",
                'Sức mạnh cộng đồng': f"{community_strength:.2f}"
            },
            'strength_indicators': self._identify_strengths(video_data),
            'weakness_indicators': self._identify_weaknesses(video_data)
        }
    
    def _benchmark_performance(self, video_data: Dict) -> Dict:
        """Benchmark performance với các tiêu chuẩn thị trường"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        # Định nghĩa benchmarks cho TikTok Vietnam
        benchmarks = {
            'Viral Content': {'min_views': 1000000, 'min_engagement_rate': 10},
            'High Performance': {'min_views': 100000, 'min_engagement_rate': 7},
            'Good Performance': {'min_views': 10000, 'min_engagement_rate': 5},
            'Average Performance': {'min_views': 1000, 'min_engagement_rate': 3},
            'Below Average': {'min_views': 0, 'min_engagement_rate': 0}
        }
        
        engagement_rate = ((likes + shares + comments) / max(views, 1)) * 100 if views > 0 else 0
        
        # Xác định level performance
        current_level = "Below Average"
        for level, criteria in benchmarks.items():
            if views >= criteria['min_views'] and engagement_rate >= criteria['min_engagement_rate']:
                current_level = level
                break
        
        return {
            'current_benchmark': current_level,
            'benchmark_score': self._calculate_benchmark_score(views, engagement_rate),
            'market_position': f"Đang ở tier: {current_level}",
            'competitive_summary': f"Video với {views:,} lượt xem và {engagement_rate:.2f}% engagement"
        }
    
    def _analyze_opportunities(self, video_data: Dict) -> Dict:
        """Phân tích cơ hội cạnh tranh"""
        
        opportunities = []
        threats = []
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        duration = video_data.get('duration', 0)
        description = video_data.get('description', '')
        
        # Phân tích cơ hội
        engagement_rate = ((likes + shares + comments) / max(views, 1)) * 100 if views > 0 else 0
        
        if engagement_rate > 5:
            opportunities.append("📈 Engagement rate cao - Có thể scale content tương tự")
        
        if shares > views * 0.01:  # > 1% share rate
            opportunities.append("🚀 Nội dung có tính lan truyền cao - Tăng cường viral marketing")
        
        if comments > views * 0.02:  # > 2% comment rate
            opportunities.append("💬 Community tương tác tích cực - Phát triển fanbase")
        
        if 15 <= duration <= 45:
            opportunities.append("⏱️ Độ dài video tối ưu - Duy trì format này")
        
        hashtag_count = description.count('#') if description else 0
        if 5 <= hashtag_count <= 8:
            opportunities.append("#️⃣ Hashtag strategy tốt - Tiếp tục tối ưu")
        
        # Phân tích threats/challenges
        if engagement_rate < 2:
            threats.append("⚠️ Engagement thấp - Nguy cơ bị algorithm giảm reach")
        
        if shares < views * 0.003:  # < 0.3% share rate
            threats.append("📉 Ít được chia sẻ - Khó viral organic")
        
        if duration > 60:
            threats.append("⏳ Video quá dài - Có thể mất viewer")
        
        if hashtag_count < 3:
            threats.append("🔍 Thiếu hashtag - Khó được discover")
        
        return {
            'opportunities': opportunities[:5],
            'threats': threats[:5],
            'opportunity_score': len(opportunities) * 20,
            'threat_level': 'Cao' if len(threats) >= 3 else 'Trung bình' if len(threats) >= 2 else 'Thấp'
        }
    
    def _generate_competitive_strategy(self, video_data: Dict) -> Dict:
        """Đưa ra chiến lược cạnh tranh"""
        
        views = video_data.get('view_count', 0)
        engagement_rate = ((video_data.get('like_count', 0) + video_data.get('share_count', 0) + 
                          video_data.get('comment_count', 0)) / max(views, 1)) * 100 if views > 0 else 0
        
        # Xác định strategy dựa trên performance hiện tại
        if views >= 100000:
            strategy_focus = "Duy trì và mở rộng"
            strategies = [
                "🎯 Tập trung vào content series để build fanbase",
                "🤝 Hợp tác với creators cùng tier",
                "📊 Phân tích sâu content viral để replicate",
                "🌟 Phát triển personal brand mạnh mẽ"
            ]
        elif views >= 10000:
            strategy_focus = "Tăng trưởng và tối ưu"
            strategies = [
                "📈 Tăng tần suất đăng bài (5-7 video/tuần)",
                "🎨 Đầu tư chất lượng content cao hơn",
                "📱 Tương tác tích cực với audience",
                "🔥 Theo sát trend và tham gia challenge"
            ]
        elif views >= 1000:
            strategy_focus = "Xây dựng nền tảng"
            strategies = [
                "🚀 Tìm niche phù hợp và consistency",
                "⏰ Tối ưu thời gian đăng (19:00-22:00)",
                "🎪 Tạo content độc đáo, có cá tính riêng",
                "📢 Sử dụng hashtag trending hiệu quả"
            ]
        else:
            strategy_focus = "Khởi động và học hỏi"
            strategies = [
                "📚 Nghiên cứu competitors thành công",
                "🎬 Cải thiện chất lượng video (ánh sáng, âm thanh)",
                "👥 Tham gia community, networking",
                "🔄 A/B test nhiều format content"
            ]
        
        return {
            'strategy_focus': strategy_focus,
            'core_strategies': strategies,
            'priority_actions': self._identify_priority_actions(video_data)
        }
    
    def _generate_market_insights(self, video_data: Dict) -> Dict:
        """Tạo market insights từ dữ liệu"""
        
        views = video_data.get('view_count', 0)
        create_time = video_data.get('create_time', 0)
        music_info = video_data.get('music_info', {})
        
        insights = []
        
        # Timing insights
        if create_time:
            upload_dt = datetime.fromtimestamp(create_time)
            hour = upload_dt.hour
            
            if 19 <= hour <= 22:
                insights.append("⏰ Đăng trong giờ vàng - Chiến lược timing tốt")
            else:
                insights.append("📅 Có thể tối ưu thời gian đăng để tăng reach")
        
        # Content trends
        if views >= 50000:
            insights.append("📊 Content đang match với market demand")
        elif views >= 5000:
            insights.append("🎯 Content có tiềm năng, cần scale up")
        else:
            insights.append("🔍 Cần research sâu hơn về market preference")
        
        # Music trends
        if music_info and music_info.get('title'):
            insights.append("🎵 Sử dụng nhạc trending - Tăng discover potential")
        else:
            insights.append("🎶 Có thể leverage nhạc trending để boost reach")
        
        return {
            'market_insights': insights,
            'trend_analysis': [
                "📱 Short-form video dominance",
                "🎵 Music-driven content trending",
                "🤳 Authentic, personal content",
                "🎪 Interactive challenges"
            ]
        }
    
    def _calculate_competitive_score(self, video_data: Dict) -> Dict:
        """Tính điểm cạnh tranh tổng thể"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        # Tính các component scores
        reach_score = min(100, views / 10000) if views > 0 else 0
        engagement_score = min(100, ((likes + comments) / max(views, 1)) * 2000) if views > 0 else 0
        viral_score = min(100, (shares / max(views, 1)) * 5000) if views > 0 else 0
        
        # Overall competitive score
        competitive_score = (reach_score * 0.4 + engagement_score * 0.4 + viral_score * 0.2)
        
        # Competitive rating
        if competitive_score >= 90:
            rating = "🏆 Dominant Player"
        elif competitive_score >= 75:
            rating = "🥇 Strong Competitor"
        elif competitive_score >= 60:
            rating = "🥈 Solid Performer"
        elif competitive_score >= 40:
            rating = "🥉 Growing Player"
        else:
            rating = "🔰 Developing"
        
        return {
            'competitive_score': round(competitive_score, 1),
            'competitive_rating': rating,
            'score_breakdown': {
                'Reach Power': round(reach_score, 1),
                'Engagement Power': round(engagement_score, 1),
                'Viral Power': round(viral_score, 1)
            }
        }
    
    # Helper methods
    def _identify_strengths(self, video_data: Dict) -> List[str]:
        """Xác định điểm mạnh"""
        strengths = []
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        if views >= 50000:
            strengths.append("✨ Reach cao - Nội dung được nhiều người xem")
        
        like_rate = (likes / max(views, 1)) * 100 if views > 0 else 0
        if like_rate >= 5:
            strengths.append("❤️ Tỷ lệ thích cao - Audience hài lòng với content")
        
        share_rate = (shares / max(views, 1)) * 100 if views > 0 else 0
        if share_rate >= 1:
            strengths.append("🚀 Tỷ lệ chia sẻ tốt - Content có tính lan truyền")
        
        comment_rate = (comments / max(views, 1)) * 100 if views > 0 else 0
        if comment_rate >= 1:
            strengths.append("💬 Tương tác comments cao - Tạo discussion tốt")
        
        return strengths[:4]
    
    def _identify_weaknesses(self, video_data: Dict) -> List[str]:
        """Xác định điểm yếu"""
        weaknesses = []
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        if views < 1000:
            weaknesses.append("📈 Reach thấp - Cần cải thiện visibility")
        
        like_rate = (likes / max(views, 1)) * 100 if views > 0 else 0
        if like_rate < 2:
            weaknesses.append("👎 Tỷ lệ thích thấp - Content chưa engaging")
        
        share_rate = (shares / max(views, 1)) * 100 if views > 0 else 0
        if share_rate < 0.3:
            weaknesses.append("📤 Ít được chia sẻ - Thiếu tính viral")
        
        comment_rate = (comments / max(views, 1)) * 100 if views > 0 else 0
        if comment_rate < 0.5:
            weaknesses.append("💭 Ít comments - Cần tăng interaction")
        
        return weaknesses[:4]
    
    def _calculate_benchmark_score(self, views: int, engagement_rate: float) -> int:
        """Tính điểm benchmark"""
        view_score = min(50, views / 20000) if views > 0 else 0
        engagement_score = min(50, engagement_rate * 5) if engagement_rate > 0 else 0
        return round(view_score + engagement_score)
    
    def _identify_priority_actions(self, video_data: Dict) -> List[str]:
        """Xác định actions ưu tiên"""
        views = video_data.get('view_count', 0)
        
        if views < 1000:
            return [
                "1. Cải thiện thumbnail và title",
                "2. Tối ưu hashtag cho discovery",
                "3. Đăng đều đặn mỗi ngày"
            ]
        elif views < 10000:
            return [
                "1. Phân tích competitor content",
                "2. Tham gia trends nóng",
                "3. Tương tác với audience"
            ]
        else:
            return [
                "1. Phát triển content series",
                "2. Collaboration và networking",
                "3. Advanced content optimization"
            ]