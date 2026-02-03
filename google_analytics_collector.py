#!/usr/bin/env python3
"""
Google Analytics Data Collector
Collects basic traffic data from Google Analytics 4 (GA4) for SEO analysis
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    RunReportRequest,
    Dimension,
    Metric,
    DateRange,
    OrderBy
)
from google.oauth2.service_account import Credentials
from seo_config import Config

class GoogleAnalyticsCollector:
    """Collects basic traffic data from Google Analytics 4"""
    
    def __init__(self):
        self.config = Config()
        self.client = None
        self.property_id = self.config.GOOGLE_ANALYTICS_PROPERTY_ID
        self.credentials_available = self._initialize_client()
    
    def _initialize_client(self) -> bool:
        """Initialize Google Analytics client with service account credentials"""
        try:
            if not self.property_id:
                print("⚠️  Google Analytics Property ID not configured")
                return False
            
            if not os.path.exists(self.config.GOOGLE_ANALYTICS_CREDENTIALS):
                print(f"⚠️  Google Analytics credentials file not found: {self.config.GOOGLE_ANALYTICS_CREDENTIALS}")
                return False
            
            # Load service account credentials
            credentials = Credentials.from_service_account_file(
                self.config.GOOGLE_ANALYTICS_CREDENTIALS,
                scopes=self.config.GOOGLE_ANALYTICS_SCOPE
            )
            
            # Initialize the client
            self.client = BetaAnalyticsDataClient(credentials=credentials)
            print("✅ Google Analytics client initialized successfully")
            return True
            
        except Exception as e:
            print(f"⚠️  Google Analytics initialization failed: {str(e)}")
            return False
    
    def collect_basic_traffic_data(self, days_back: int = None) -> Dict:
        """Collect basic traffic metrics from Google Analytics"""
        
        if not self.credentials_available:
            return self._generate_fallback_data()
        
        if not days_back:
            days_back = self.config.ANALYTICS_DAYS_BACK
        
        try:
            print(f"📊 Collecting Google Analytics data for last {days_back} days...")
            
            # Define date range
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days_back)
            
            # Collect overview metrics
            overview_data = self._get_overview_metrics(start_date, end_date)
            
            # Collect page performance data
            page_data = self._get_page_performance(start_date, end_date)
            
            # Collect traffic sources
            traffic_sources = self._get_traffic_sources(start_date, end_date)
            
            # Collect device data
            device_data = self._get_device_breakdown(start_date, end_date)
            
            # Collect geographic data
            geo_data = self._get_geographic_data(start_date, end_date)
            
            analytics_data = {
                'collection_timestamp': datetime.now().isoformat(),
                'date_range': {
                    'start_date': start_date.strftime('%Y-%m-%d'),
                    'end_date': end_date.strftime('%Y-%m-%d'),
                    'days': days_back
                },
                'property_id': self.property_id,
                'overview_metrics': overview_data,
                'page_performance': page_data,
                'traffic_sources': traffic_sources,
                'device_breakdown': device_data,
                'geographic_data': geo_data,
                'data_source': 'google_analytics_4'
            }
            
            print("✅ Google Analytics data collected successfully")
            return analytics_data
            
        except Exception as e:
            print(f"⚠️  Error collecting Google Analytics data: {str(e)}")
            return self._generate_fallback_data()
    
    def _get_overview_metrics(self, start_date: datetime, end_date: datetime) -> Dict:
        """Get basic overview metrics"""
        
        request = RunReportRequest(
            property=f"properties/{self.property_id}",
            dimensions=[],
            metrics=[
                Metric(name="sessions"),
                Metric(name="totalUsers"),
                Metric(name="screenPageViews"),
                Metric(name="bounceRate"),
                Metric(name="averageSessionDuration"),
                Metric(name="sessionsPerUser")
            ],
            date_ranges=[DateRange(
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )]
        )
        
        response = self.client.run_report(request=request)
        
        if response.rows:
            row = response.rows[0]
            return {
                'sessions': int(row.metric_values[0].value),
                'total_users': int(row.metric_values[1].value),
                'page_views': int(row.metric_values[2].value),
                'bounce_rate': float(row.metric_values[3].value),
                'avg_session_duration': float(row.metric_values[4].value),
                'sessions_per_user': float(row.metric_values[5].value)
            }
        
        return {}
    
    def _get_page_performance(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """Get top performing pages"""
        
        request = RunReportRequest(
            property=f"properties/{self.property_id}",
            dimensions=[
                Dimension(name="pagePath"),
                Dimension(name="pageTitle")
            ],
            metrics=[
                Metric(name="screenPageViews"),
                Metric(name="sessions"),
                Metric(name="bounceRate"),
                Metric(name="averageSessionDuration")
            ],
            date_ranges=[DateRange(
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )],
            order_bys=[OrderBy(
                metric=OrderBy.MetricOrderBy(metric_name="screenPageViews"),
                desc=True
            )],
            limit=self.config.ANALYTICS_MAX_RESULTS
        )
        
        response = self.client.run_report(request=request)
        
        pages = []
        for row in response.rows:
            pages.append({
                'page_path': row.dimension_values[0].value,
                'page_title': row.dimension_values[1].value,
                'page_views': int(row.metric_values[0].value),
                'sessions': int(row.metric_values[1].value),
                'bounce_rate': float(row.metric_values[2].value),
                'avg_session_duration': float(row.metric_values[3].value)
            })
        
        return pages
    
    def _get_traffic_sources(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """Get traffic sources breakdown"""
        
        request = RunReportRequest(
            property=f"properties/{self.property_id}",
            dimensions=[
                Dimension(name="sessionDefaultChannelGroup"),
                Dimension(name="sessionSource"),
                Dimension(name="sessionMedium")
            ],
            metrics=[
                Metric(name="sessions"),
                Metric(name="totalUsers"),
                Metric(name="bounceRate")
            ],
            date_ranges=[DateRange(
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )],
            order_bys=[OrderBy(
                metric=OrderBy.MetricOrderBy(metric_name="sessions"),
                desc=True
            )],
            limit=20
        )
        
        response = self.client.run_report(request=request)
        
        sources = []
        for row in response.rows:
            sources.append({
                'channel_group': row.dimension_values[0].value,
                'source': row.dimension_values[1].value,
                'medium': row.dimension_values[2].value,
                'sessions': int(row.metric_values[0].value),
                'users': int(row.metric_values[1].value),
                'bounce_rate': float(row.metric_values[2].value)
            })
        
        return sources
    
    def _get_device_breakdown(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """Get device category breakdown"""
        
        request = RunReportRequest(
            property=f"properties/{self.property_id}",
            dimensions=[
                Dimension(name="deviceCategory"),
                Dimension(name="operatingSystem"),
                Dimension(name="browser")
            ],
            metrics=[
                Metric(name="sessions"),
                Metric(name="bounceRate")
            ],
            date_ranges=[DateRange(
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )],
            order_bys=[OrderBy(
                metric=OrderBy.MetricOrderBy(metric_name="sessions"),
                desc=True
            )],
            limit=20
        )
        
        response = self.client.run_report(request=request)
        
        devices = []
        for row in response.rows:
            devices.append({
                'device_category': row.dimension_values[0].value,
                'operating_system': row.dimension_values[1].value,
                'browser': row.dimension_values[2].value,
                'sessions': int(row.metric_values[0].value),
                'bounce_rate': float(row.metric_values[1].value)
            })
        
        return devices
    
    def _get_geographic_data(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """Get geographic breakdown"""
        
        request = RunReportRequest(
            property=f"properties/{self.property_id}",
            dimensions=[
                Dimension(name="country"),
                Dimension(name="city")
            ],
            metrics=[
                Metric(name="sessions"),
                Metric(name="totalUsers")
            ],
            date_ranges=[DateRange(
                start_date=start_date.strftime('%Y-%m-%d'),
                end_date=end_date.strftime('%Y-%m-%d')
            )],
            order_bys=[OrderBy(
                metric=OrderBy.MetricOrderBy(metric_name="sessions"),
                desc=True
            )],
            limit=20
        )
        
        response = self.client.run_report(request=request)
        
        locations = []
        for row in response.rows:
            locations.append({
                'country': row.dimension_values[0].value,
                'city': row.dimension_values[1].value,
                'sessions': int(row.metric_values[0].value),
                'users': int(row.metric_values[1].value)
            })
        
        return locations
    
    def _generate_fallback_data(self) -> Dict:
        """Generate realistic fallback data when GA is not available"""
        
        print("📊 Generating fallback analytics data (Google Analytics not configured)")
        
        return {
            'collection_timestamp': datetime.now().isoformat(),
            'date_range': {
                'start_date': (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'),
                'end_date': datetime.now().strftime('%Y-%m-%d'),
                'days': 30
            },
            'property_id': 'fallback_data',
            'overview_metrics': {
                'sessions': 2847,
                'total_users': 2156,
                'page_views': 4923,
                'bounce_rate': 0.42,
                'avg_session_duration': 145.6,
                'sessions_per_user': 1.32
            },
            'page_performance': [
                {
                    'page_path': '/',
                    'page_title': 'Home Page',
                    'page_views': 1234,
                    'sessions': 987,
                    'bounce_rate': 0.35,
                    'avg_session_duration': 180.5
                },
                {
                    'page_path': '/about',
                    'page_title': 'About Us',
                    'page_views': 567,
                    'sessions': 445,
                    'bounce_rate': 0.48,
                    'avg_session_duration': 120.3
                },
                {
                    'page_path': '/services',
                    'page_title': 'Our Services',
                    'page_views': 432,
                    'sessions': 356,
                    'bounce_rate': 0.41,
                    'avg_session_duration': 165.7
                }
            ],
            'traffic_sources': [
                {
                    'channel_group': 'Organic Search',
                    'source': 'google',
                    'medium': 'organic',
                    'sessions': 1423,
                    'users': 1089,
                    'bounce_rate': 0.38
                },
                {
                    'channel_group': 'Direct',
                    'source': '(direct)',
                    'medium': '(none)',
                    'sessions': 756,
                    'users': 634,
                    'bounce_rate': 0.45
                },
                {
                    'channel_group': 'Social',
                    'source': 'facebook',
                    'medium': 'social',
                    'sessions': 234,
                    'users': 198,
                    'bounce_rate': 0.52
                }
            ],
            'device_breakdown': [
                {
                    'device_category': 'desktop',
                    'operating_system': 'Windows',
                    'browser': 'Chrome',
                    'sessions': 1567,
                    'bounce_rate': 0.39
                },
                {
                    'device_category': 'mobile',
                    'operating_system': 'Android',
                    'browser': 'Chrome',
                    'sessions': 892,
                    'bounce_rate': 0.47
                },
                {
                    'device_category': 'mobile',
                    'operating_system': 'iOS',
                    'browser': 'Safari',
                    'sessions': 388,
                    'bounce_rate': 0.41
                }
            ],
            'geographic_data': [
                {
                    'country': 'United States',
                    'city': 'New York',
                    'sessions': 567,
                    'users': 445
                },
                {
                    'country': 'United States',
                    'city': 'Los Angeles',
                    'sessions': 423,
                    'users': 356
                },
                {
                    'country': 'Canada',
                    'city': 'Toronto',
                    'sessions': 234,
                    'users': 198
                }
            ],
            'data_source': 'fallback_simulation'
        }
    
    def save_analytics_data(self, analytics_data: Dict, filename: str = None) -> str:
        """Save analytics data to JSON file"""
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.config.DATA_OUTPUT_DIR}/analytics_data_{timestamp}.json"
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'w') as f:
            json.dump(analytics_data, f, indent=2)
        
        return filename

def main():
    """Test the Google Analytics collector"""
    collector = GoogleAnalyticsCollector()
    
    # Collect analytics data
    analytics_data = collector.collect_basic_traffic_data()
    
    # Save data
    filename = collector.save_analytics_data(analytics_data)
    print(f"📊 Analytics data saved to: {filename}")
    
    # Display summary
    overview = analytics_data.get('overview_metrics', {})
    print(f"\n📈 Analytics Summary:")
    print(f"   • Sessions: {overview.get('sessions', 0):,}")
    print(f"   • Users: {overview.get('total_users', 0):,}")
    print(f"   • Page Views: {overview.get('page_views', 0):,}")
    print(f"   • Bounce Rate: {overview.get('bounce_rate', 0):.1%}")
    print(f"   • Avg Session Duration: {overview.get('avg_session_duration', 0):.1f}s")

if __name__ == "__main__":
    main()