from typing import Dict


class ContentOptimizer:
    def __init__(self):
        self.optimal_times = {
            'weekdays': ['19:00', '20:00', '21:00'],
            'weekend': ['20:00', '21:00', '22:00']
        }
    
    def optimize_content(self, video_data: Dict) -> Dict:
        views = video_data.get('view_count', 0)
        likes = video_data.get('like_count', 0)
        shares = video_data.get('share_count', 0)
        comments = video_data.get('comment_count', 0)
        
        engagement_rate = ((likes + shares + comments) / max(views, 1)) * 100 if views > 0 else 0
        
        return {
            'performance_level': f"Engagement: {engagement_rate:.2f}%",
            'engagement_rate': round(engagement_rate, 2),
            'optimization_score': min(100, engagement_rate * 10),
            'suggestions': ["Tăng cường tương tác với audience"],
            'timing_analysis': {'optimal_times': self.optimal_times},
            'content_metrics': {
                'Lượt xem': f"{views:,}",
                'Tỷ lệ tương tác': f"{engagement_rate:.2f}%"
            }
        }