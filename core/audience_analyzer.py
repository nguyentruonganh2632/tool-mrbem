"""
Công Cụ Phân Tích Đối Tượng Người Xem - Web Scraping Data
Phân tích đối tượng người xem dựa trên dữ liệu thật từ Web Scraping
"""
from typing import Dict, List
from datetime import datetime, timedelta


class AudienceAnalyzer:
    """Phân tích đối tượng người xem từ dữ liệu Web Scraping"""
    
    def __init__(self):
        pass
    
    def analyze_audience(self, video_data: Dict) -> Dict:
        """Phân tích audience từ dữ liệu Web Scraping"""
        
        # Phân tích engagement thực từ video data
        audience_engagement = self._analyze_real_engagement(video_data)
        
        # Phân tích chất lượng audience từ metrics thực
        audience_quality = self._analyze_real_audience_quality(video_data)
        
        # Phân tích patterns từ dữ liệu thực
        engagement_patterns = self._analyze_real_patterns(video_data)
        
        # Phân tích performance từ scraping data
        performance_analysis = self._analyze_performance_metrics(video_data)
        
        # Tạo insights từ dữ liệu thực
        insights = self._generate_real_insights(video_data)
        
        return {
            'audience_engagement': audience_engagement,
            'audience_quality': audience_quality,
            'engagement_patterns': engagement_patterns,
            'performance_analysis': performance_analysis,
            'insights': insights,
            'summary': self._generate_audience_summary(video_data)
        }
    
    def _analyze_real_engagement(self, video_data: Dict) -> Dict:
        """Phân tích engagement thực từ Web Scraping data"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        # Tính engagement rate thực
        total_engagement = likes + shares + comments
        engagement_rate = (total_engagement / max(views, 1)) * 100 if views > 0 else 0
        
        # Phân tích chất lượng engagement
        like_ratio = (likes / max(views, 1)) * 100 if views > 0 else 0
        comment_ratio = (comments / max(views, 1)) * 100 if views > 0 else 0
        share_ratio = (shares / max(views, 1)) * 100 if views > 0 else 0
        
        # Đánh giá chất lượng engagement
        if engagement_rate >= 10:
            quality = "Xuất sắc"
        elif engagement_rate >= 7:
            quality = "Tốt"
        elif engagement_rate >= 4:
            quality = "Trung bình"
        elif engagement_rate >= 2:
            quality = "Thấp"
        else:
            quality = "Rất thấp"
        
        return {
            'engagement_rate': round(engagement_rate, 2),
            'engagement_quality': quality,
            'like_rate': round(like_ratio, 2),
            'comment_rate': round(comment_ratio, 2),
            'share_rate': round(share_ratio, 2),
            'total_interactions': total_engagement,
            'engagement_breakdown': {
                'Lượt thích': f"{likes:,}",
                'Bình luận': f"{comments:,}",
                'Chia sẻ': f"{shares:,}"
            }
        }
    
    def _analyze_real_audience_quality(self, video_data: Dict) -> Dict:
        """Phân tích chất lượng audience từ dữ liệu thực"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        comments = video_data.get('comment_count', 0)
        duration = video_data.get('duration', 15)  # seconds
        
        # Tính tỷ lệ tương tác / lượt xem
        interaction_rate = ((likes + comments) / max(views, 1)) * 100 if views > 0 else 0
        
        # Phân tích độ dài video vs engagement
        optimal_duration = 15 <= duration <= 60
        duration_score = 100 if optimal_duration else max(50, 100 - abs(duration - 37.5) * 1.3)
        
        # Đánh giá audience quality dựa trên metrics
        if interaction_rate >= 5:
            audience_quality = "Rất cao"
            quality_score = 90 + min(10, interaction_rate - 5)
        elif interaction_rate >= 3:
            audience_quality = "Cao"
            quality_score = 70 + (interaction_rate - 3) * 10
        elif interaction_rate >= 1.5:
            audience_quality = "Trung bình"
            quality_score = 50 + (interaction_rate - 1.5) * 13.3
        elif interaction_rate >= 0.5:
            audience_quality = "Thấp"
            quality_score = 30 + (interaction_rate - 0.5) * 20
        else:
            audience_quality = "Rất thấp"
            quality_score = max(10, interaction_rate * 60)
        
        return {
            'audience_quality': audience_quality,
            'quality_score': round(quality_score, 1),
            'interaction_rate': round(interaction_rate, 3),
            'duration_optimization': round(duration_score, 1),
            'metrics': {
                'Lượt xem': f"{views:,}",
                'Tỷ lệ tương tác': f"{interaction_rate:.3f}%",
                'Độ dài video': f"{duration}s",
                'Điểm chất lượng': f"{quality_score:.1f}/100"
            }
        }
    
    def _analyze_real_patterns(self, video_data: Dict) -> Dict:
        """Phân tích patterns từ dữ liệu thực"""
        
        # Thời gian upload
        upload_time = video_data.get('upload_time', '')
        create_time = video_data.get('create_time', 0)
        
        # Phân tích thời gian upload tối ưu
        if create_time:
            upload_dt = datetime.fromtimestamp(create_time)
            hour = upload_dt.hour
            
            if 19 <= hour <= 22:
                timing_score = "Tuyệt vời (Giờ vàng)"
            elif 17 <= hour <= 19 or 12 <= hour <= 14:
                timing_score = "Tốt"
            elif 6 <= hour <= 9:
                timing_score = "Khá"
            else:
                timing_score = "Cần cải thiện"
        else:
            timing_score = "Không xác định"
        
        # Phân tích hashtags từ description
        description = video_data.get('description', '')
        hashtag_count = description.count('#') if description else 0
        
        hashtag_optimization = "Tốt" if 3 <= hashtag_count <= 8 else \
                              "Cần cải thiện" if hashtag_count > 8 else \
                              "Thiếu hashtag"
        
        # Phân tích music/sound
        music_info = video_data.get('music_info', {})
        has_music = bool(music_info and music_info.get('title'))
        
        return {
            'upload_timing': timing_score,
            'hashtag_optimization': hashtag_optimization,
            'hashtag_count': hashtag_count,
            'has_music': has_music,
            'music_title': music_info.get('title', 'Không có') if music_info else 'Không có',
            'content_metrics': {
                'Thời gian đăng': upload_time or 'Không xác định',
                'Số hashtag': hashtag_count,
                'Âm thanh': 'Có' if has_music else 'Không',
                'Điểm timing': timing_score
            }
        }
    
    def _analyze_performance_metrics(self, video_data: Dict) -> Dict:
        """Phân tích performance từ scraping metrics"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        # Tính viral potential
        total_engagement = likes + shares + comments
        viral_score = min(100, (total_engagement / max(views, 1)) * 1000) if views > 0 else 0
        
        # Phân tích performance level
        if views >= 1000000:
            performance_level = "Viral"
        elif views >= 100000:
            performance_level = "Rất tốt"
        elif views >= 10000:
            performance_level = "Tốt"
        elif views >= 1000:
            performance_level = "Trung bình"
        else:
            performance_level = "Thấp"
        
        # Tính growth potential
        engagement_velocity = total_engagement / max(views, 1) if views > 0 else 0
        growth_potential = min(100, engagement_velocity * 2000)
        
        return {
            'performance_level': performance_level,
            'viral_score': round(viral_score, 1),
            'growth_potential': round(growth_potential, 1),
            'engagement_velocity': round(engagement_velocity, 4),
            'performance_metrics': {
                'Lượt xem': f"{views:,}",
                'Tổng tương tác': f"{total_engagement:,}",
                'Điểm viral': f"{viral_score:.1f}/100",
                'Tiềm năng phát triển': f"{growth_potential:.1f}/100"
            }
        }
    
    def _generate_real_insights(self, video_data: Dict) -> List[str]:
        """Tạo insights từ dữ liệu thực"""
        
        insights = []
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        comments = video_data.get('comment_count', 0)
        shares = video_data.get('share_count', 0)
        
        # Insight về performance
        if views >= 100000:
            insights.append(f"🔥 Video đạt {views:,} lượt xem - Performance xuất sắc!")
        elif views >= 10000:
            insights.append(f"📈 Video có {views:,} lượt xem - Đang tăng trưởng tốt")
        elif views >= 1000:
            insights.append(f"👀 Video đạt {views:,} lượt xem - Cần tối ưu thêm")
        
        # Insight về engagement
        engagement_rate = ((likes + comments + shares) / max(views, 1)) * 100 if views > 0 else 0
        if engagement_rate >= 10:
            insights.append(f"💎 Tỷ lệ tương tác {engagement_rate:.1f}% - Audience rất tích cực!")
        elif engagement_rate >= 5:
            insights.append(f"✨ Tỷ lệ tương tác {engagement_rate:.1f}% - Audience hứng thú")
        elif engagement_rate >= 2:
            insights.append(f"👥 Tỷ lệ tương tác {engagement_rate:.1f}% - Cần cải thiện content")
        
        # Insight về shares
        share_rate = (shares / max(views, 1)) * 100 if views > 0 else 0
        if share_rate >= 2:
            insights.append(f"🚀 Tỷ lệ chia sẻ {share_rate:.1f}% - Content có tính lan truyền cao!")
        elif share_rate >= 0.5:
            insights.append(f"📤 Tỷ lệ chia sẻ {share_rate:.1f}% - Content đáng chia sẻ")
        
        # Insight về comments
        comment_rate = (comments / max(views, 1)) * 100 if views > 0 else 0
        if comment_rate >= 1:
            insights.append(f"💬 Tỷ lệ bình luận {comment_rate:.1f}% - Audience rất tích cực thảo luận")
        
        # Insight về music
        music_info = video_data.get('music_info', {})
        if music_info and music_info.get('title'):
            insights.append(f"🎵 Sử dụng nhạc: {music_info.get('title')} - Tăng sức hấp dẫn")
        
        return insights[:5]  # Trả về tối đa 5 insights
    
    def _generate_audience_summary(self, video_data: Dict) -> Dict:
        """Tạo tóm tắt audience analysis từ dữ liệu thực"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        comments = video_data.get('comment_count', 0)
        shares = video_data.get('share_count', 0)
        
        # Tính các metrics chính
        total_engagement = likes + comments + shares
        engagement_rate = (total_engagement / max(views, 1)) * 100 if views > 0 else 0
        
        # Đánh giá tổng thể
        if engagement_rate >= 10 and views >= 50000:
            overall_rating = "Xuất sắc"
        elif engagement_rate >= 7 and views >= 10000:
            overall_rating = "Rất tốt"
        elif engagement_rate >= 4 and views >= 1000:
            overall_rating = "Tốt"
        elif engagement_rate >= 2:
            overall_rating = "Trung bình"
        else:
            overall_rating = "Cần cải thiện"
        
        # Recommendations dựa trên data thực
        recommendations = []
        
        if engagement_rate < 3:
            recommendations.append("Cải thiện nội dung để tăng tương tác")
        if shares < views * 0.005:
            recommendations.append("Tạo content có tính lan truyền cao hơn")
        if comments < views * 0.01:
            recommendations.append("Khuyến khích audience bình luận nhiều hơn")
        
        return {
            'overall_rating': overall_rating,
            'engagement_score': round(engagement_rate, 2),
            'total_reach': f"{views:,} lượt xem",
            'interaction_summary': f"{total_engagement:,} tương tác",
            'key_strength': self._identify_key_strength(video_data),
            'recommendations': recommendations[:3]
        }
    
    def _identify_key_strength(self, video_data: Dict) -> str:
        """Xác định điểm mạnh chính của video"""
        
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        comments = video_data.get('comment_count', 0)
        shares = video_data.get('share_count', 0)
        
        if views == 0:
            return "Cần tăng độ phủ sóng"
        
        like_rate = likes / max(views, 1)
        comment_rate = comments / max(views, 1)
        share_rate = shares / max(views, 1)
        
        # Tìm điểm mạnh nhất
        rates = {
            'Khả năng thu hút lượt thích': like_rate,
            'Khả năng tạo thảo luận': comment_rate,
            'Khả năng lan truyền': share_rate
        }
        
        strongest = max(rates, key=rates.get)
        
        if rates[strongest] == 0:
            return "Cần tăng tương tác tổng thể"
        
        return strongest