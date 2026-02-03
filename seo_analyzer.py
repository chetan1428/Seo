import json
from typing import Dict, List, Tuple
from datetime import datetime
import os
from seo_config import Config

class SEOAnalyzer:
    """Analyzes SEO data and generates insights including keyword analysis"""
    
    def __init__(self):
        self.config = Config()
    
    def analyze_basic_metrics(self, basic_metrics: Dict) -> Dict:
        """Analyze basic SEO metrics and identify issues"""
        analysis = {
            'title_analysis': self._analyze_title(basic_metrics),
            'meta_description_analysis': self._analyze_meta_description(basic_metrics),
            'content_analysis': self._analyze_content_structure(basic_metrics),
            'technical_analysis': self._analyze_technical_metrics(basic_metrics)
        }
        return analysis
    
    def analyze_extracted_keywords(self, keywords_data: List[Dict]) -> Dict:
        """Analyze extracted keywords for SEO insights"""
        if not keywords_data:
            return {'status': 'no_data', 'message': 'No keywords data available'}
        
        # Analyze keyword distribution
        total_keywords = len(keywords_data)
        top_10_keywords = keywords_data[:10]
        
        # Calculate keyword density patterns
        frequencies = [k['frequency'] for k in keywords_data]
        total_frequency = sum(frequencies)
        avg_frequency = total_frequency / len(frequencies) if frequencies else 0
        
        # Identify keyword categories
        brand_keywords = [k for k in keywords_data if any(brand in k['keyword'].lower() 
                         for brand in ['apple', 'google', 'microsoft', 'amazon', 'facebook', 'meta'])]
        
        action_keywords = [k for k in keywords_data if any(action in k['keyword'].lower() 
                          for action in ['buy', 'shop', 'learn', 'watch', 'download', 'get', 'try', 'start'])]
        
        product_keywords = [k for k in keywords_data if any(product in k['keyword'].lower() 
                           for product in ['iphone', 'ipad', 'mac', 'watch', 'airpods', 'tv', 'pro', 'plus'])]
        
        # SEO keyword analysis
        analysis = {
            'total_keywords': total_keywords,
            'total_frequency': total_frequency,
            'average_frequency': round(avg_frequency, 2),
            'top_keywords': top_10_keywords,
            'keyword_categories': {
                'brand_keywords': len(brand_keywords),
                'action_keywords': len(action_keywords),
                'product_keywords': len(product_keywords)
            },
            'keyword_density_analysis': self._analyze_keyword_density(keywords_data),
            'seo_recommendations': self._generate_keyword_seo_recommendations(keywords_data),
            'content_gaps': self._identify_content_gaps(keywords_data)
        }
        
        return analysis
    
    def _analyze_keyword_density(self, keywords_data: List[Dict]) -> Dict:
        """Analyze keyword density for SEO optimization"""
        if not keywords_data:
            return {}
        
        # Get top keyword frequency
        top_frequency = keywords_data[0]['frequency'] if keywords_data else 0
        
        # Categorize keywords by frequency
        high_frequency = [k for k in keywords_data if k['frequency'] > top_frequency * 0.3]
        medium_frequency = [k for k in keywords_data if top_frequency * 0.1 < k['frequency'] <= top_frequency * 0.3]
        low_frequency = [k for k in keywords_data if k['frequency'] <= top_frequency * 0.1]
        
        return {
            'high_frequency_keywords': len(high_frequency),
            'medium_frequency_keywords': len(medium_frequency),
            'low_frequency_keywords': len(low_frequency),
            'top_keyword_dominance': round((top_frequency / sum(k['frequency'] for k in keywords_data)) * 100, 2),
            'keyword_distribution': 'balanced' if len(medium_frequency) > len(high_frequency) else 'top_heavy'
        }
    
    def _generate_keyword_seo_recommendations(self, keywords_data: List[Dict]) -> List[str]:
        """Generate SEO recommendations based on keyword analysis"""
        recommendations = []
        
        if not keywords_data:
            return ['No keywords found - improve content depth and variety']
        
        # Analyze top keywords
        top_keyword = keywords_data[0]
        top_frequency = top_keyword['frequency']
        
        # Check keyword diversity
        if top_frequency > sum(k['frequency'] for k in keywords_data[1:6]):
            recommendations.append(f"Reduce over-optimization of '{top_keyword['keyword']}' - diversify content")
        
        # Check for action keywords
        action_keywords = [k for k in keywords_data[:20] if any(action in k['keyword'].lower() 
                          for action in ['buy', 'shop', 'learn', 'get', 'try', 'start', 'download'])]
        
        if len(action_keywords) < 3:
            recommendations.append("Add more action-oriented keywords to improve conversion potential")
        
        # Check for long-tail opportunities
        single_word_keywords = [k for k in keywords_data if ' ' not in k['keyword']]
        if len(single_word_keywords) > len(keywords_data) * 0.8:
            recommendations.append("Develop more long-tail keyword content for better targeting")
        
        # Check keyword balance
        if len(keywords_data) < 30:
            recommendations.append("Expand content to include more diverse keywords and topics")
        
        return recommendations[:5]  # Return top 5 recommendations
    
    def _identify_content_gaps(self, keywords_data: List[Dict]) -> List[str]:
        """Identify potential content gaps based on keyword analysis"""
        gaps = []
        
        if not keywords_data:
            return ['No keyword data available for gap analysis']
        
        # Check for missing common SEO keywords
        common_seo_terms = ['how', 'what', 'why', 'when', 'where', 'best', 'top', 'guide', 'tips', 'review']
        found_seo_terms = [term for term in common_seo_terms 
                          if any(term in k['keyword'].lower() for k in keywords_data)]
        
        if len(found_seo_terms) < 3:
            gaps.append("Add more informational content (how-to, guides, tips)")
        
        # Check for question-based content
        question_keywords = [k for k in keywords_data if any(q in k['keyword'].lower() 
                            for q in ['how', 'what', 'why', 'when', 'where'])]
        
        if len(question_keywords) < 2:
            gaps.append("Create FAQ or question-based content for better search visibility")
        
        # Check for comparison content
        comparison_keywords = [k for k in keywords_data if any(comp in k['keyword'].lower() 
                              for comp in ['vs', 'versus', 'compare', 'best', 'top'])]
        
        if len(comparison_keywords) == 0:
            gaps.append("Add comparison content to capture competitive searches")
        
        return gaps[:3]  # Return top 3 content gaps
    
    def _analyze_title(self, metrics: Dict) -> Dict:
        """Analyze title tag"""
        title_length = metrics.get('title_length', 0)
        title = metrics.get('title', '')
        
        issues = []
        recommendations = []
        
        if title_length == 0:
            issues.append("Missing title tag")
            recommendations.append("Add a descriptive title tag")
        elif title_length < 30:
            issues.append("Title too short")
            recommendations.append("Expand title to 50-60 characters for better SEO")
        elif title_length > 60:
            issues.append("Title too long")
            recommendations.append("Shorten title to under 60 characters to avoid truncation")
        
        return {
            'title': title,
            'length': title_length,
            'status': 'good' if 30 <= title_length <= 60 else 'needs_improvement',
            'issues': issues,
            'recommendations': recommendations
        }
    
    def _analyze_meta_description(self, metrics: Dict) -> Dict:
        """Analyze meta description"""
        desc_length = metrics.get('meta_description_length', 0)
        description = metrics.get('meta_description', '')
        
        issues = []
        recommendations = []
        
        if desc_length == 0:
            issues.append("Missing meta description")
            recommendations.append("Add a compelling meta description")
        elif desc_length < 120:
            issues.append("Meta description too short")
            recommendations.append("Expand to 150-160 characters for better SERP visibility")
        elif desc_length > 160:
            issues.append("Meta description too long")
            recommendations.append("Shorten to under 160 characters to avoid truncation")
        
        return {
            'description': description,
            'length': desc_length,
            'status': 'good' if 120 <= desc_length <= 160 else 'needs_improvement',
            'issues': issues,
            'recommendations': recommendations
        }
    
    def _analyze_content_structure(self, metrics: Dict) -> Dict:
        """Analyze content structure"""
        h1_count = metrics.get('h1_count', 0)
        h2_count = metrics.get('h2_count', 0)
        
        issues = []
        recommendations = []
        
        if h1_count == 0:
            issues.append("Missing H1 tag")
            recommendations.append("Add a single H1 tag for main heading")
        elif h1_count > 1:
            issues.append("Multiple H1 tags found")
            recommendations.append("Use only one H1 tag per page")
        
        if h2_count == 0:
            issues.append("No H2 tags found")
            recommendations.append("Add H2 tags to structure your content")
        
        return {
            'h1_count': h1_count,
            'h2_count': h2_count,
            'status': 'good' if h1_count == 1 and h2_count > 0 else 'needs_improvement',
            'issues': issues,
            'recommendations': recommendations
        }
    
    def _analyze_technical_metrics(self, metrics: Dict) -> Dict:
        """Analyze technical SEO metrics"""
        images_without_alt = metrics.get('images_without_alt', 0)
        total_images = metrics.get('total_images', 0)
        page_size = metrics.get('page_size_kb', 0)
        response_time = metrics.get('response_time_ms', 0)
        
        issues = []
        recommendations = []
        
        if images_without_alt > 0:
            issues.append(f"{images_without_alt} images missing alt text")
            recommendations.append("Add descriptive alt text to all images")
        
        if page_size > 1000:  # 1MB
            issues.append("Large page size")
            recommendations.append("Optimize images and reduce page size")
        
        if response_time > 3000:  # 3 seconds
            issues.append("Slow page load time")
            recommendations.append("Optimize server response time and page resources")
        
        return {
            'images_without_alt': images_without_alt,
            'total_images': total_images,
            'page_size_kb': page_size,
            'response_time_ms': response_time,
            'status': 'good' if images_without_alt == 0 and page_size < 1000 and response_time < 3000 else 'needs_improvement',
            'issues': issues,
            'recommendations': recommendations
        }
    
    def analyze_analytics_data(self, analytics_data: Dict) -> Dict:
        """Analyze Google Analytics data for SEO insights"""
        if not analytics_data or analytics_data.get('data_source') == 'fallback_simulation':
            return {'status': 'no_data', 'message': 'No Google Analytics data available'}
        
        overview = analytics_data.get('overview_metrics', {})
        pages = analytics_data.get('page_performance', [])
        sources = analytics_data.get('traffic_sources', [])
        devices = analytics_data.get('device_breakdown', [])
        
        # Analyze traffic quality
        bounce_rate = overview.get('bounce_rate', 0)
        avg_session_duration = overview.get('avg_session_duration', 0)
        sessions_per_user = overview.get('sessions_per_user', 0)
        
        # Analyze organic search performance
        organic_traffic = next((s for s in sources if 'organic' in s.get('medium', '').lower()), {})
        organic_sessions = organic_traffic.get('sessions', 0)
        total_sessions = overview.get('sessions', 1)
        organic_percentage = (organic_sessions / total_sessions) * 100 if total_sessions > 0 else 0
        
        # Analyze page performance
        top_pages = sorted(pages, key=lambda x: x.get('page_views', 0), reverse=True)[:5]
        high_bounce_pages = [p for p in pages if p.get('bounce_rate', 0) > 0.7][:5]
        
        # Analyze device performance
        mobile_sessions = sum(d.get('sessions', 0) for d in devices if d.get('device_category', '').lower() == 'mobile')
        mobile_percentage = (mobile_sessions / total_sessions) * 100 if total_sessions > 0 else 0
        
        analysis = {
            'traffic_quality': {
                'bounce_rate': bounce_rate,
                'avg_session_duration': avg_session_duration,
                'sessions_per_user': sessions_per_user,
                'quality_score': self._calculate_traffic_quality_score(bounce_rate, avg_session_duration, sessions_per_user)
            },
            'organic_search_performance': {
                'organic_sessions': organic_sessions,
                'organic_percentage': round(organic_percentage, 1),
                'organic_bounce_rate': organic_traffic.get('bounce_rate', 0),
                'seo_effectiveness': 'excellent' if organic_percentage > 60 else 'good' if organic_percentage > 40 else 'needs_improvement'
            },
            'page_performance_insights': {
                'top_performing_pages': top_pages,
                'high_bounce_rate_pages': high_bounce_pages,
                'total_pages_analyzed': len(pages)
            },
            'mobile_optimization': {
                'mobile_sessions': mobile_sessions,
                'mobile_percentage': round(mobile_percentage, 1),
                'mobile_friendly_score': 'excellent' if mobile_percentage > 60 else 'good' if mobile_percentage > 40 else 'needs_improvement'
            },
            'traffic_sources_analysis': {
                'total_sources': len(sources),
                'top_sources': sources[:5],
                'source_diversity': 'good' if len(sources) > 5 else 'limited'
            },
            'seo_recommendations': self._generate_analytics_seo_recommendations(
                bounce_rate, organic_percentage, mobile_percentage, high_bounce_pages
            )
        }
        
        return analysis
    
    def _calculate_traffic_quality_score(self, bounce_rate: float, avg_duration: float, sessions_per_user: float) -> str:
        """Calculate overall traffic quality score"""
        score = 0
        
        # Bounce rate scoring (lower is better)
        if bounce_rate < 0.3:
            score += 40
        elif bounce_rate < 0.5:
            score += 30
        elif bounce_rate < 0.7:
            score += 20
        else:
            score += 10
        
        # Session duration scoring (higher is better)
        if avg_duration > 180:  # 3 minutes
            score += 30
        elif avg_duration > 120:  # 2 minutes
            score += 25
        elif avg_duration > 60:  # 1 minute
            score += 15
        else:
            score += 5
        
        # Sessions per user (higher is better)
        if sessions_per_user > 2:
            score += 30
        elif sessions_per_user > 1.5:
            score += 25
        elif sessions_per_user > 1.2:
            score += 15
        else:
            score += 5
        
        if score >= 80:
            return 'excellent'
        elif score >= 60:
            return 'good'
        elif score >= 40:
            return 'fair'
        else:
            return 'poor'
    
    def _generate_analytics_seo_recommendations(self, bounce_rate: float, organic_percentage: float, 
                                              mobile_percentage: float, high_bounce_pages: List[Dict]) -> List[str]:
        """Generate SEO recommendations based on analytics data"""
        recommendations = []
        
        # Bounce rate recommendations
        if bounce_rate > 0.6:
            recommendations.append("High bounce rate detected - improve page loading speed and content relevance")
        elif bounce_rate > 0.4:
            recommendations.append("Moderate bounce rate - optimize page content and user experience")
        
        # Organic traffic recommendations
        if organic_percentage < 40:
            recommendations.append("Low organic search traffic - focus on SEO optimization and content marketing")
        elif organic_percentage < 60:
            recommendations.append("Good organic traffic base - expand keyword targeting and content depth")
        
        # Mobile optimization recommendations
        if mobile_percentage > 60:
            recommendations.append("High mobile traffic - ensure mobile page speed and UX are optimized")
        elif mobile_percentage > 40:
            recommendations.append("Significant mobile traffic - prioritize mobile-first design improvements")
        
        # Page-specific recommendations
        if high_bounce_pages:
            recommendations.append(f"Optimize {len(high_bounce_pages)} pages with high bounce rates for better engagement")
        
        return recommendations[:5]
    
    def analyze_search_console_data(self, search_data: List[Dict]) -> Dict:
        if not search_data:
            return {}
        
        # Calculate key metrics
        total_impressions = sum(item['impressions'] for item in search_data)
        total_clicks = sum(item['clicks'] for item in search_data)
        avg_ctr = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
        avg_position = sum(item['position'] for item in search_data) / len(search_data)
        
        # Top performing keywords
        top_keywords = sorted(search_data, key=lambda x: x['clicks'], reverse=True)[:5]
        
        # Keywords with high impressions but low CTR
        low_ctr_keywords = [k for k in search_data if k['impressions'] > 100 and k['ctr'] < 3.0][:5]
        
        # Keywords ranking on page 2+ (position > 10)
        page2_keywords = [k for k in search_data if k['position'] > 10][:5]
        
        return {
            'summary': {
                'total_impressions': int(total_impressions),
                'total_clicks': int(total_clicks),
                'average_ctr': round(avg_ctr, 2),
                'average_position': round(avg_position, 1)
            },
            'top_keywords': top_keywords,
            'low_ctr_opportunities': low_ctr_keywords,
            'page2_opportunities': page2_keywords
        }
    
    def generate_simple_chart_data(self, search_data: List[Dict]) -> Dict:
        """Generate simple chart data without matplotlib"""
        if not search_data:
            return {}
        
        # Top keywords by clicks
        top_clicks = sorted(search_data, key=lambda x: x['clicks'], reverse=True)[:8]
        
        # Top keywords by impressions
        top_impressions = sorted(search_data, key=lambda x: x['impressions'], reverse=True)[:8]
        
        return {
            'top_clicks_data': {
                'keywords': [k['keyword'] for k in top_clicks],
                'clicks': [k['clicks'] for k in top_clicks]
            },
            'top_impressions_data': {
                'keywords': [k['keyword'] for k in top_impressions],
                'impressions': [k['impressions'] for k in top_impressions]
            },
            'ctr_position_data': {
                'positions': [k['position'] for k in search_data],
                'ctrs': [k['ctr'] for k in search_data]
            }
        }
    
    def analyze_all_data(self, seo_data: Dict, keywords_data: List[Dict] = None, analytics_data: Dict = None) -> Dict:
        """Perform comprehensive analysis of all SEO data including keywords and analytics"""
        analysis_results = {
            'timestamp': datetime.now().isoformat(),
            'basic_metrics_analysis': {},
            'search_console_analysis': {},
            'keyword_analysis': {},
            'analytics_analysis': {},
            'chart_data': {},
            'overall_score': 0,
            'priority_recommendations': []
        }
        
        # Analyze basic metrics
        if 'basic_metrics' in seo_data and seo_data['basic_metrics']:
            analysis_results['basic_metrics_analysis'] = self.analyze_basic_metrics(seo_data['basic_metrics'])
        
        # Analyze search console data
        if 'search_console' in seo_data and seo_data['search_console']:
            analysis_results['search_console_analysis'] = self.analyze_search_console_data(seo_data['search_console'])
            analysis_results['chart_data'] = self.generate_simple_chart_data(seo_data['search_console'])
        
        # Analyze extracted keywords
        if keywords_data:
            analysis_results['keyword_analysis'] = self.analyze_extracted_keywords(keywords_data)
        
        # Analyze Google Analytics data
        if analytics_data:
            analysis_results['analytics_analysis'] = self.analyze_analytics_data(analytics_data)
        
        # Calculate overall score and priority recommendations
        analysis_results['overall_score'] = self._calculate_overall_score(analysis_results)
        analysis_results['priority_recommendations'] = self._get_priority_recommendations(analysis_results)
        
        return analysis_results
    
    def _calculate_overall_score(self, analysis: Dict) -> int:
        """Calculate overall SEO score (0-100)"""
        score = 100
        
        # Deduct points for basic metrics issues
        basic_analysis = analysis.get('basic_metrics_analysis', {})
        for category in basic_analysis.values():
            if isinstance(category, dict) and category.get('status') == 'needs_improvement':
                score -= 10
        
        # Adjust based on search console performance
        search_analysis = analysis.get('search_console_analysis', {})
        if search_analysis:
            summary = search_analysis.get('summary', {})
            avg_ctr = summary.get('average_ctr', 0)
            avg_position = summary.get('average_position', 10)
            
            if avg_ctr < 3:
                score -= 15
            if avg_position > 5:
                score -= 10
        
        return max(0, score)
    
    def _get_priority_recommendations(self, analysis: Dict) -> List[str]:
        """Get top priority recommendations including keyword insights"""
        recommendations = []
        
        # Collect all recommendations
        basic_analysis = analysis.get('basic_metrics_analysis', {})
        for category in basic_analysis.values():
            if isinstance(category, dict):
                recommendations.extend(category.get('recommendations', []))
        
        # Add search console based recommendations
        search_analysis = analysis.get('search_console_analysis', {})
        if search_analysis:
            if search_analysis.get('low_ctr_opportunities'):
                recommendations.append("Optimize meta descriptions for keywords with high impressions but low CTR")
            if search_analysis.get('page2_opportunities'):
                recommendations.append("Focus on improving rankings for keywords on page 2 (positions 11-20)")
        
        # Add keyword-based recommendations
        keyword_analysis = analysis.get('keyword_analysis', {})
        if keyword_analysis and 'seo_recommendations' in keyword_analysis:
            recommendations.extend(keyword_analysis['seo_recommendations'])
        
        return recommendations[:5]  # Return top 5 recommendations

if __name__ == "__main__":
    # Test the analyzer
    analyzer = SEOAnalyzer()
    print("SEO Analyzer initialized successfully!")