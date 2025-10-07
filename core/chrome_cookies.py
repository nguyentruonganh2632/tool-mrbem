#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chrome Cookie Reader - No Admin Required
Đọc cookies từ Chrome mà không cần quyền admin bằng cách copy database
"""

import os
import shutil
import sqlite3
import tempfile
from typing import List, Dict
from pathlib import Path


class ChromeCookieReader:
    """Read Chrome cookies without admin permission"""
    
    def __init__(self):
        """Initialize cookie reader"""
        self.chrome_cookie_path = self._find_chrome_cookies_path()
    
    def _find_chrome_cookies_path(self) -> Path:
        """Find Chrome cookies database path"""
        # Chrome cookies path on Windows
        local_app_data = os.environ.get('LOCALAPPDATA', '')
        chrome_path = Path(local_app_data) / 'Google' / 'Chrome' / 'User Data' / 'Default' / 'Network' / 'Cookies'
        
        if chrome_path.exists():
            return chrome_path
        
        # Try alternate profile
        chrome_path = Path(local_app_data) / 'Google' / 'Chrome' / 'User Data' / 'Profile 1' / 'Network' / 'Cookies'
        if chrome_path.exists():
            return chrome_path
            
        return None
    
    def get_cookies(self, domain: str = 'tiktok.com') -> List[Dict]:
        """
        Get cookies for a domain from Chrome
        
        Args:
            domain: Domain to get cookies for (e.g., 'tiktok.com')
            
        Returns:
            List of cookie dictionaries
        """
        if not self.chrome_cookie_path or not self.chrome_cookie_path.exists():
            return []
        
        cookies = []
        temp_db = None
        
        try:
            # Copy database to temp file (avoid locked file issue)
            with tempfile.NamedTemporaryFile(delete=False, suffix='.db') as temp_file:
                temp_db = temp_file.name
            
            # Try multiple times if file is locked
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    shutil.copy2(self.chrome_cookie_path, temp_db)
                    break
                except (PermissionError, OSError) as e:
                    if attempt == max_retries - 1:
                        # Last attempt failed - try to read directly despite lock
                        try:
                            # Connect directly to locked file (read-only)
                            conn = sqlite3.connect(f'file:{self.chrome_cookie_path}?mode=ro', uri=True)
                            cursor = conn.cursor()
                            
                            # Query cookies
                            query = """
                                SELECT name, value, host_key, path, expires_utc, is_secure, is_httponly
                                FROM cookies
                                WHERE host_key LIKE ?
                            """
                            
                            cursor.execute(query, (f'%{domain}%',))
                            
                            for row in cursor.fetchall():
                                name, value, host_key, path, expires_utc, is_secure, is_httponly = row
                                
                                if value:
                                    cookies.append({
                                        'name': name,
                                        'value': value,
                                        'domain': host_key,
                                        'path': path,
                                        'expires': expires_utc,
                                        'secure': bool(is_secure),
                                        'httpOnly': bool(is_httponly)
                                    })
                            
                            conn.close()
                            return cookies
                            
                        except Exception as direct_error:
                            print(f"⚠️ Cannot read cookies: Chrome is running. Please close Chrome first.")
                            return []
                    
                    # Wait a bit before retry
                    import time
                    time.sleep(0.1)
            
            # If copy succeeded, read from temp file
            if os.path.exists(temp_db) and os.path.getsize(temp_db) > 0:
                conn = sqlite3.connect(temp_db)
                cursor = conn.cursor()
                
                # Query cookies
                query = """
                    SELECT name, value, host_key, path, expires_utc, is_secure, is_httponly
                    FROM cookies
                    WHERE host_key LIKE ?
                """
                
                cursor.execute(query, (f'%{domain}%',))
                
                for row in cursor.fetchall():
                    name, value, host_key, path, expires_utc, is_secure, is_httponly = row
                    
                    if value:
                        cookies.append({
                            'name': name,
                            'value': value,
                            'domain': host_key,
                            'path': path,
                            'expires': expires_utc,
                            'secure': bool(is_secure),
                            'httpOnly': bool(is_httponly)
                        })
                
                conn.close()
            
        except Exception as e:
            print(f"⚠️ Error reading Chrome cookies: {e}")
        
        finally:
            # Clean up temp file
            if temp_db and os.path.exists(temp_db):
                try:
                    os.remove(temp_db)
                except:
                    pass
        
        return cookies
    
    def cookies_to_requests_format(self, cookies: List[Dict]) -> Dict:
        """
        Convert cookies to requests session format
        
        Args:
            cookies: List of cookie dictionaries
            
        Returns:
            Dictionary in requests cookie jar format
        """
        cookie_dict = {}
        for cookie in cookies:
            cookie_dict[cookie['name']] = cookie['value']
        return cookie_dict


def get_tiktok_cookies() -> List[Dict]:
    """
    Get TikTok cookies from Chrome - No admin required
    
    Returns:
        List of TikTok cookies
    """
    reader = ChromeCookieReader()
    return reader.get_cookies('tiktok.com')


if __name__ == '__main__':
    # Test
    print("Testing Chrome Cookie Reader...")
    cookies = get_tiktok_cookies()
    print(f"Found {len(cookies)} TikTok cookies")
    
    if cookies:
        print("\nSample cookies:")
        for cookie in cookies[:3]:
            print(f"  - {cookie['name']}: {cookie['value'][:20]}...")
