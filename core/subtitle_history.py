#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Subtitle History Manager
Quản lý lịch sử và favorites cho subtitle extraction
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional


class SubtitleHistory:
    """Manage history and favorites for subtitle extraction"""
    
    def __init__(self):
        """Initialize history manager"""
        self.history_file = os.path.join('config', 'subtitle_history.json')
        self.favorites_file = os.path.join('config', 'subtitle_favorites.json')
        
        # Ensure config directory exists
        os.makedirs('config', exist_ok=True)
        
        self.history = self._load_history()
        self.favorites = self._load_favorites()
    
    def _load_history(self) -> List[Dict]:
        """Load history from file"""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading history: {e}")
        
        return []
    
    def _load_favorites(self) -> List[Dict]:
        """Load favorites from file"""
        try:
            if os.path.exists(self.favorites_file):
                with open(self.favorites_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading favorites: {e}")
        
        return []
    
    def _save_history(self):
        """Save history to file"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def _save_favorites(self):
        """Save favorites to file"""
        try:
            with open(self.favorites_file, 'w', encoding='utf-8') as f:
                json.dump(self.favorites, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving favorites: {e}")
    
    def add_to_history(self, url: str, subtitle_data: Dict):
        """Add extraction to history"""
        try:
            # Create history entry
            entry = {
                'url': url,
                'video_id': subtitle_data.get('video_id', ''),
                'author': subtitle_data.get('author', 'unknown'),
                'duration': subtitle_data.get('duration', 0),
                'language': subtitle_data.get('language', 'unknown'),
                'available_languages': subtitle_data.get('available_languages', []),
                'has_subtitle': subtitle_data.get('has_subtitle', False),
                'extraction_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'success': subtitle_data.get('success', False)
            }
            
            # Remove duplicate URLs
            self.history = [h for h in self.history if h.get('url') != url]
            
            # Add to beginning
            self.history.insert(0, entry)
            
            # Keep only latest 100 entries
            if len(self.history) > 100:
                self.history = self.history[:100]
            
            self._save_history()
            
        except Exception as e:
            print(f"Error adding to history: {e}")
    
    def add_to_favorites(self, url: str, subtitle_data: Dict, note: str = ""):
        """Add to favorites"""
        try:
            # Check if already in favorites
            if self.is_favorite(url):
                return False
            
            # Create favorite entry
            entry = {
                'url': url,
                'video_id': subtitle_data.get('video_id', ''),
                'author': subtitle_data.get('author', 'unknown'),
                'duration': subtitle_data.get('duration', 0),
                'language': subtitle_data.get('language', 'unknown'),
                'available_languages': subtitle_data.get('available_languages', []),
                'has_subtitle': subtitle_data.get('has_subtitle', False),
                'added_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'note': note,
                'success': subtitle_data.get('success', False)
            }
            
            self.favorites.append(entry)
            self._save_favorites()
            return True
            
        except Exception as e:
            print(f"Error adding to favorites: {e}")
            return False
    
    def remove_from_favorites(self, url: str) -> bool:
        """Remove from favorites"""
        try:
            original_count = len(self.favorites)
            self.favorites = [f for f in self.favorites if f.get('url') != url]
            
            if len(self.favorites) < original_count:
                self._save_favorites()
                return True
            return False
            
        except Exception as e:
            print(f"Error removing from favorites: {e}")
            return False
    
    def is_favorite(self, url: str) -> bool:
        """Check if URL is in favorites"""
        return any(f.get('url') == url for f in self.favorites)
    
    def get_history(self, limit: int = 20) -> List[Dict]:
        """Get recent history"""
        return self.history[:limit]
    
    def get_favorites(self) -> List[Dict]:
        """Get all favorites"""
        return self.favorites
    
    def search_history(self, query: str) -> List[Dict]:
        """Search in history"""
        query = query.lower()
        results = []
        
        for entry in self.history:
            if (query in entry.get('author', '').lower() or 
                query in entry.get('video_id', '').lower() or
                query in entry.get('url', '').lower()):
                results.append(entry)
        
        return results
    
    def clear_history(self):
        """Clear all history"""
        self.history = []
        self._save_history()
    
    def get_stats(self) -> Dict:
        """Get extraction statistics"""
        total_extractions = len(self.history)
        successful_extractions = sum(1 for h in self.history if h.get('success'))
        
        # Language stats
        languages = {}
        for entry in self.history:
            lang = entry.get('language', 'unknown')
            languages[lang] = languages.get(lang, 0) + 1
        
        # Author stats
        authors = {}
        for entry in self.history:
            author = entry.get('author', 'unknown')
            if author != 'unknown':
                authors[author] = authors.get(author, 0) + 1
        
        return {
            'total_extractions': total_extractions,
            'successful_extractions': successful_extractions,
            'success_rate': successful_extractions / max(total_extractions, 1) * 100,
            'total_favorites': len(self.favorites),
            'most_common_languages': dict(sorted(languages.items(), key=lambda x: x[1], reverse=True)[:5]),
            'most_extracted_authors': dict(sorted(authors.items(), key=lambda x: x[1], reverse=True)[:5])
        }