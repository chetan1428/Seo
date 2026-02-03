import json
import pandas as pd
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from bs4 import BeautifulSoup
import os
from seo_config import Config

class SEODataCollector:
    """Collects SEO data from various sources"""
    
    def __init__(self):
        self.config = Config()
        self.ensure_directories()
    
    def ensure_directories(self):
        """Create necessary directories"""
        os.makedirs(self.config.DATA_OUTPUT_DIR, exist_ok=True)
        os.makedirs(self.config.REPORTS_OUTPUT_DIR, exist_ok=True)
    
    def collect_basic_seo_metrics(self, url: str) -> Dict:
        """
        Collect basic SEO metrics from a webpage
        This is a fallback method when APIs are not available
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic SEO elements
            title = soup.find('title')
            meta_description = soup.find('meta', attrs={'name': 'description'})
            h1_tags = soup.find_all('h1')
            h2_tags = soup.find_all('h2')
            images = soup.find_all('img')
            links = soup.find_all('a')
            
            # Calculate metrics
            metrics = {
                'url': url,
                'title': title.text.strip() if title else '',
                'title_length': len(title.text.strip()) if title else 0,
                'meta_description': meta_description.get('content', '') if meta_description else '',
                'meta_description_length': len(meta_description.get('content', '')) if meta_description else 0,
                'h1_count': len(h1_tags),
                'h2_count': len(h2_tags),
                'total_images': len(images),
                'images_without_alt': len([img for img in images if not img.get('alt')]),
                'internal_links': len([link for link in links if link.get('href', '').startswith('/')]),
                'external_links': len([link for link in links if link.get('href', '').startswith('http')]),
                'page_size_kb': len(response.content) / 1024,
                'response_time_ms': response.elapsed.total_seconds() * 1000,
                'status_code': response.status_code,
                'collected_at': datetime.now().isoformat()
            }
            
            return metrics
            
        except Exception as e:
            print(f"Error collecting SEO metrics for {url}: {str(e)}")
            return {}
    
    def simulate_search_console_data(self, url: str) -> List[Dict]:
        """
        Simulate Google Search Console data for demonstration
        In production, this would connect to the actual API
        """
        # Simulated keyword data
        keywords_data = [
            {'keyword': 'python tutorial', 'impressions': 1250, 'clicks': 89, 'position': 3.2, 'ctr': 7.12},
            {'keyword': 'web development', 'impressions': 980, 'clicks': 45, 'position': 5.8, 'ctr': 4.59},
            {'keyword': 'seo optimization', 'impressions': 750, 'clicks': 67, 'position': 2.1, 'ctr': 8.93},
            {'keyword': 'machine learning', 'impressions': 650, 'clicks': 23, 'position': 8.5, 'ctr': 3.54},
            {'keyword': 'data analysis', 'impressions': 580, 'clicks': 41, 'position': 4.2, 'ctr': 7.07},
            {'keyword': 'automation tools', 'impressions': 420, 'clicks': 19, 'position': 6.7, 'ctr': 4.52},
            {'keyword': 'api integration', 'impressions': 380, 'clicks': 28, 'position': 3.9, 'ctr': 7.37},
            {'keyword': 'langchain tutorial', 'impressions': 320, 'clicks': 35, 'position': 2.8, 'ctr': 10.94},
        ]
        
        # Add timestamp and URL
        for item in keywords_data:
            item['url'] = url
            item['date'] = datetime.now().strftime('%Y-%m-%d')
        
        return keywords_data
    
    def collect_all_data(self, url: str) -> Dict:
        """Collect all available SEO data"""
        print(f"Collecting SEO data for: {url}")
        
        # Collect basic metrics
        basic_metrics = self.collect_basic_seo_metrics(url)
        
        # Collect search console data (simulated)
        search_console_data = self.simulate_search_console_data(url)
        
        # Combine all data
        seo_data = {
            'basic_metrics': basic_metrics,
            'search_console': search_console_data,
            'collection_timestamp': datetime.now().isoformat()
        }
        
        # Save to file
        filename = f"{self.config.DATA_OUTPUT_DIR}/seo_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(seo_data, f, indent=2)
        
        print(f"Data saved to: {filename}")
        return seo_data

if __name__ == "__main__":
    collector = SEODataCollector()
    data = collector.collect_all_data("https://example.com")
    print("SEO data collection completed!")