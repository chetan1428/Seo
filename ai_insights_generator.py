from groq import Groq
import json
from typing import Dict, List
from datetime import datetime
from seo_config import Config

class AIInsightsGenerator:
    """Generates AI-powered SEO insights using Groq (Llama models) with intelligent fallbacks"""
    
    def __init__(self):
        self.config = Config()
        self.client = None
        self.api_available = self._initialize_llm()
        
    def _initialize_llm(self):
        """Initialize Groq LLM with fallback handling"""
        try:
            print(f"🔑 Checking Groq API key: {self.config.GROQ_API_KEY[:10] if self.config.GROQ_API_KEY else 'None'}...")
            
            if not self.config.GROQ_API_KEY or self.config.GROQ_API_KEY == 'your_groq_api_key_here':
                print("⚠️  No valid Groq API key found - using intelligent fallback mode")
                return False
            
            self.client = Groq(api_key=self.config.GROQ_API_KEY)
            print("✅ Groq API client initialized successfully")
            return True
        except Exception as e:
            print(f"⚠️  Groq API initialization failed - using intelligent fallback mode: {str(e)}")
            return False
    
    def _generate_intelligent_fallback_summary(self, analysis_data: Dict) -> str:
        """Generate intelligent SEO summary based on analysis data"""
        score = analysis_data.get('overall_score', 0)
        basic_analysis = analysis_data.get('basic_metrics_analysis', {})
        search_analysis = analysis_data.get('search_console_analysis', {})
        
        # Analyze the data to create intelligent insights
        issues = []
        strengths = []
        
        # Check basic metrics
        if basic_analysis:
            for category, data in basic_analysis.items():
                if isinstance(data, dict):
                    if data.get('status') == 'needs_improvement':
                        issues.extend(data.get('issues', []))
                    elif data.get('status') == 'good':
                        strengths.append(f"Good {category.replace('_', ' ')}")
        
        # Check search performance
        if search_analysis and 'summary' in search_analysis:
            summary = search_analysis['summary']
            ctr = summary.get('average_ctr', 0)
            position = summary.get('average_position', 10)
            
            if ctr > 5:
                strengths.append("Strong click-through rates")
            if position < 5:
                strengths.append("Good average search positions")
            if ctr < 3:
                issues.append("Low click-through rates need optimization")
            if position > 7:
                issues.append("Search positions need improvement")
        
        # Generate summary based on score
        if score >= 80:
            performance_assessment = "Your website demonstrates strong SEO fundamentals with excellent optimization."
        elif score >= 60:
            performance_assessment = "Your website shows good SEO potential with several areas for strategic improvement."
        elif score >= 40:
            performance_assessment = "Your website has basic SEO elements but requires focused optimization efforts."
        else:
            performance_assessment = "Your website needs comprehensive SEO improvements across multiple areas."
        
        summary = f"""
**SEO Performance Overview:**

{performance_assessment}

**Key Strengths:**
{chr(10).join(f'- {strength}' for strength in strengths[:3]) if strengths else '- Basic website structure in place'}

**Areas for Improvement:**
{chr(10).join(f'- {issue}' for issue in issues[:3]) if issues else '- Continue monitoring and optimization'}

**Overall Assessment:**
With an SEO score of {score}/100, your website {'exceeds' if score >= 80 else 'meets' if score >= 60 else 'approaches'} industry standards. Focus on the identified improvement areas to enhance organic search performance.
"""
        return summary
    
    def _generate_intelligent_keyword_insights(self, search_console_data: List[Dict]) -> str:
        """Generate intelligent keyword insights based on data patterns"""
        if not search_console_data:
            return "No search console data available for keyword analysis."
        
        # Analyze keyword patterns
        total_keywords = len(search_console_data)
        top_performers = sorted(search_console_data, key=lambda x: x['clicks'], reverse=True)[:3]
        high_impression_low_ctr = [k for k in search_console_data if k['impressions'] > 100 and k['ctr'] < 3.0]
        page2_opportunities = [k for k in search_console_data if k['position'] > 10]
        
        insights = f"""
**Keyword Strategy Analysis:**

**Performance Overview:**
- Total tracked keywords: {total_keywords}
- Top performing keywords show strong user engagement
- {len(high_impression_low_ctr)} keywords have optimization potential

**Top Performers Analysis:**
Your best-performing keywords ({', '.join([k['keyword'] for k in top_performers])}) demonstrate:
- Strong search intent alignment
- Good content relevance and user satisfaction
- Effective title and meta description optimization

**Optimization Opportunities:**
{f"- {len(high_impression_low_ctr)} high-impression keywords with low CTR need meta description optimization" if high_impression_low_ctr else "- Current keywords are performing well"}
{f"- {len(page2_opportunities)} keywords ranking on page 2 could benefit from content enhancement" if page2_opportunities else "- Most keywords have strong positions"}

**Strategic Recommendations:**
- Focus on improving meta descriptions for high-impression, low-CTR keywords
- Enhance content depth for keywords ranking positions 11-20
- Consider long-tail keyword expansion based on top performers
"""
        return insights
    
    def _categorize_keywords(self, keywords: List[Dict]) -> Dict:
        """Categorize keywords by type and relevance"""
        categories = {
            'brand_terms': [],
            'product_service': [],
            'action_words': [],
            'technical_terms': [],
            'general_terms': []
        }
        
        # Define keyword patterns
        brand_indicators = ['cpr', 'aed', 'bls', 'acls', 'pals', 'ahca']
        action_indicators = ['get', 'register', 'complete', 'pass', 'download', 'login', 'receive']
        product_indicators = ['course', 'certification', 'certificate', 'training', 'exam', 'test']
        technical_indicators = ['bloodborne', 'pathogens', 'healthcare', 'combo', 'nationally']
        
        for keyword in keywords[:20]:  # Analyze top 20 keywords
            kw = keyword['keyword'].lower()
            
            if any(brand in kw for brand in brand_indicators):
                categories['brand_terms'].append(keyword)
            elif any(action in kw for action in action_indicators):
                categories['action_words'].append(keyword)
            elif any(product in kw for product in product_indicators):
                categories['product_service'].append(keyword)
            elif any(tech in kw for tech in technical_indicators):
                categories['technical_terms'].append(keyword)
            else:
                categories['general_terms'].append(keyword)
        
        return categories
    
    def _generate_real_keyword_insights(self, extracted_keywords: List[Dict]) -> str:
        """Generate insights based on real extracted keywords"""
        if not extracted_keywords:
            return "No extracted keywords available for analysis."
        
        # Get top keywords from actual extraction
        top_keywords = extracted_keywords[:5]
        total_keywords = len(extracted_keywords)
        
        # Analyze keyword patterns
        top_keyword_names = [k['keyword'] for k in top_keywords]
        frequencies = [k['frequency'] for k in top_keywords]
        
        insights = f"""
**Real Keyword Analysis:**

**Extracted Keywords Overview:**
- Total keywords found: {total_keywords}
- Top keywords extracted from actual content
- Analysis based on real website content and frequency

**Top Performing Keywords (by frequency):**
{chr(10).join([f"- **{k['keyword']}** ({k['frequency']} occurrences)" for k in top_keywords])}

**Content Strategy Insights:**
Your most prominent keywords ({', '.join(top_keyword_names)}) demonstrate:
- Strong content focus and brand alignment
- Clear topical authority in your domain
- Consistent messaging across website content

**Keyword Optimization Opportunities:**
- Leverage high-frequency keywords in meta descriptions
- Create content around secondary keywords for broader reach
- Develop long-tail variations of your top keywords
- Consider semantic keyword expansion

**Content Recommendations:**
- Build more content around your top keywords: {', '.join(top_keyword_names[:3])}
- Create supporting content for related terms
- Optimize existing pages for keyword density balance
"""
        return insights
    
    def _generate_intelligent_technical_recommendations(self, basic_metrics: Dict) -> str:
        """Generate intelligent technical recommendations based on metrics"""
        if not basic_metrics:
            return "No technical metrics available for analysis."
        
        recommendations = []
        priority_issues = []
        
        # Analyze title
        title_length = basic_metrics.get('title_length', 0)
        if title_length == 0:
            priority_issues.append("Add a descriptive title tag")
        elif title_length < 30:
            recommendations.append("Expand title to 50-60 characters for better SEO")
        elif title_length > 60:
            recommendations.append("Shorten title to under 60 characters to avoid truncation")
        
        # Analyze meta description
        desc_length = basic_metrics.get('meta_description_length', 0)
        if desc_length == 0:
            priority_issues.append("Add a compelling meta description")
        elif desc_length < 120:
            recommendations.append("Expand meta description to 150-160 characters")
        elif desc_length > 160:
            recommendations.append("Shorten meta description to under 160 characters")
        
        # Analyze structure
        h1_count = basic_metrics.get('h1_count', 0)
        if h1_count == 0:
            priority_issues.append("Add a single H1 tag for main heading")
        elif h1_count > 1:
            recommendations.append("Use only one H1 tag per page")
        
        # Analyze images
        images_without_alt = basic_metrics.get('images_without_alt', 0)
        if images_without_alt > 0:
            recommendations.append("Add descriptive alt text to all images")
        
        # Analyze performance
        page_size = basic_metrics.get('page_size_kb', 0)
        response_time = basic_metrics.get('response_time_ms', 0)
        
        if page_size > 1000:
            recommendations.append("Optimize images and reduce page size")
        if response_time > 3000:
            recommendations.append("Improve server response time and page speed")
        
        tech_recommendations = f"""
**Technical SEO Assessment:**

**Priority Issues (Immediate Action Required):**
{chr(10).join(f'1. {issue}' for issue in priority_issues[:3]) if priority_issues else 'No critical issues found'}

**Optimization Opportunities:**
{chr(10).join(f'- {rec}' for rec in recommendations[:5]) if recommendations else '- Technical foundation is solid'}

**Performance Metrics:**
- Page size: {page_size:.1f}KB {'(Good)' if page_size < 500 else '(Needs optimization)' if page_size > 1000 else '(Acceptable)'}
- Response time: {response_time:.0f}ms {'(Excellent)' if response_time < 1000 else '(Good)' if response_time < 3000 else '(Needs improvement)'}

**Best Practices:**
- Implement structured data markup for rich snippets
- Ensure mobile-friendly responsive design
- Optimize Core Web Vitals for better user experience
- Regular SEO audits and monitoring
"""
        return tech_recommendations
    
    def _generate_intelligent_action_plan(self, analysis_data: Dict) -> str:
        """Generate intelligent 30-day action plan based on analysis"""
        score = analysis_data.get('overall_score', 0)
        recommendations = analysis_data.get('priority_recommendations', [])
        
        # Prioritize actions based on score and issues
        week1_actions = []
        week2_actions = []
        week3_actions = []
        week4_actions = []
        
        # Week 1 - Critical fixes
        if score < 60:
            week1_actions.extend([
                "Fix missing or problematic title tags",
                "Add compelling meta descriptions",
                "Implement proper heading structure (H1, H2)"
            ])
        else:
            week1_actions.extend([
                "Optimize existing meta descriptions for better CTR",
                "Review and enhance title tag effectiveness",
                "Audit heading structure for improvements"
            ])
        
        # Week 2-3 - Content and optimization
        week2_actions.extend([
            "Optimize high-impression, low-CTR keyword pages",
            "Enhance internal linking structure",
            "Add missing alt text to images"
        ])
        
        week3_actions.extend([
            "Improve content for page 2 ranking keywords",
            "Implement structured data markup",
            "Optimize page load speeds"
        ])
        
        # Week 4 - Monitoring and advanced optimization
        week4_actions.extend([
            "Set up enhanced SEO monitoring and tracking",
            "Create content calendar for ongoing optimization",
            "Plan next phase improvements based on results"
        ])
        
        action_plan = f"""
**30-Day SEO Action Plan:**

**Week 1 - Critical Fixes (Days 1-7):**
{chr(10).join(f'- {action}' for action in week1_actions)}
- Success Metric: Improve SEO score by 10-15 points

**Week 2 - Content Optimization (Days 8-14):**
{chr(10).join(f'- {action}' for action in week2_actions)}
- Success Metric: 10% improvement in average CTR

**Week 3 - Technical Enhancement (Days 15-21):**
{chr(10).join(f'- {action}' for action in week3_actions)}
- Success Metric: Page load time under 3 seconds

**Week 4 - Monitoring & Strategy (Days 22-30):**
{chr(10).join(f'- {action}' for action in week4_actions)}
- Success Metric: Establish baseline metrics for ongoing optimization

**Key Performance Indicators to Track:**
- Overall SEO score improvement
- Organic click-through rate increase
- Average keyword position enhancement
- Page load speed optimization
- Search console impression and click growth
"""
        return action_plan
    
    def generate_seo_summary(self, analysis_data: Dict) -> str:
        """Generate comprehensive SEO summary using AI or intelligent fallback"""
        
        if not self.api_available:
            return self._generate_intelligent_fallback_summary(analysis_data)
        
        # Include keyword analysis in the prompt if available
        keyword_info = ""
        if 'keyword_analysis' in analysis_data and analysis_data['keyword_analysis']:
            ka = analysis_data['keyword_analysis']
            top_keywords = [k['keyword'] for k in ka.get('top_keywords', [])[:5]]
            keyword_info = f"""
            
            KEYWORD ANALYSIS:
            - Total keywords found: {ka.get('total_keywords', 0)}
            - Top keywords: {', '.join(top_keywords)}
            - Keyword categories: {ka.get('keyword_categories', {})}
            - SEO recommendations: {ka.get('seo_recommendations', [])}
            """
        
        prompt = f"""
        You are an expert SEO consultant. Analyze the following SEO data and provide a comprehensive summary.
        
        SEO Analysis Data:
        {json.dumps(analysis_data, indent=2)}
        {keyword_info}
        
        Please provide:
        1. A brief overview of the current SEO performance
        2. Key strengths identified in the data (including keyword strategy)
        3. Main areas of concern or weakness
        4. Overall assessment of the website's SEO health
        5. Keyword optimization insights if available
        
        Keep the summary concise but informative, focusing on actionable insights.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.config.GROQ_MODEL,
                max_tokens=self.config.MAX_TOKENS,
                temperature=self.config.TEMPERATURE
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
            return self._generate_intelligent_fallback_summary(analysis_data)
    
    def generate_keyword_insights(self, search_console_data: List[Dict], extracted_keywords: List[Dict] = None) -> str:
        """Generate keyword-specific insights using real extracted keywords when available"""
        
        # Prioritize real extracted keywords over simulated search console data
        if extracted_keywords:
            if not self.api_available:
                return self._generate_real_keyword_insights(extracted_keywords)
            
            # Use real extracted keywords for AI analysis
            top_keywords = extracted_keywords[:10]
            keyword_summary = {
                'source': 'real_extraction',
                'total_keywords': len(extracted_keywords),
                'top_keywords': top_keywords,
                'keyword_categories': self._categorize_keywords(extracted_keywords),
                'frequency_analysis': {
                    'highest_frequency': extracted_keywords[0]['frequency'] if extracted_keywords else 0,
                    'average_frequency': sum(k['frequency'] for k in extracted_keywords[:10]) / min(10, len(extracted_keywords)) if extracted_keywords else 0
                }
            }
            
            prompt = f"""
            As an SEO expert, analyze these REAL extracted keywords from the website content and provide strategic insights:
            
            Real Keyword Data (extracted from actual website content):
            {json.dumps(keyword_summary, indent=2)}
            
            Please provide:
            1. Analysis of the most prominent keywords and their content relevance
            2. Content strategy recommendations based on keyword frequency patterns
            3. SEO optimization opportunities using these actual keywords
            4. Suggestions for expanding content around high-frequency keywords
            5. Long-tail keyword opportunities based on the extracted terms
            
            Focus on actionable strategies using these REAL keywords to improve organic search performance.
            """
            
            try:
                response = self.client.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model=self.config.GROQ_MODEL,
                    max_tokens=self.config.MAX_TOKENS,
                    temperature=self.config.TEMPERATURE
                )
                return response.choices[0].message.content
            except Exception as e:
                print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
                return self._generate_real_keyword_insights(extracted_keywords)
        
        # Fallback to search console data if no extracted keywords
        if not self.api_available:
            return self._generate_intelligent_keyword_insights(search_console_data)
        
        if not search_console_data:
            return "No search console data or extracted keywords available for keyword analysis."
        
        # Prepare keyword data summary
        keyword_summary = {
            'source': 'search_console',
            'total_keywords': len(search_console_data),
            'top_performers': sorted(search_console_data, key=lambda x: x['clicks'], reverse=True)[:5],
            'high_impression_low_ctr': [k for k in search_console_data if k['impressions'] > 100 and k['ctr'] < 3.0][:5],
            'page_2_opportunities': [k for k in search_console_data if k['position'] > 10][:5]
        }
        
        prompt = f"""
        As an SEO expert, analyze this keyword performance data and provide strategic insights:
        
        Keyword Data:
        {json.dumps(keyword_summary, indent=2)}
        
        Please provide:
        1. Analysis of top-performing keywords and what makes them successful
        2. Opportunities for improving CTR on high-impression, low-CTR keywords
        3. Strategy for keywords ranking on page 2 (positions 11-20)
        4. Content optimization recommendations based on keyword patterns
        
        Focus on actionable strategies that can improve organic search performance.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.config.GROQ_MODEL,
                max_tokens=self.config.MAX_TOKENS,
                temperature=self.config.TEMPERATURE
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
            return self._generate_intelligent_keyword_insights(search_console_data)
    
    def generate_technical_recommendations(self, basic_metrics: Dict) -> str:
        """Generate technical SEO recommendations"""
        
        if not self.api_available:
            return self._generate_intelligent_technical_recommendations(basic_metrics)
        
        if not basic_metrics:
            return "No technical metrics available for analysis."
        
        prompt = f"""
        As a technical SEO specialist, analyze these website metrics and provide recommendations:
        
        Technical Metrics:
        {json.dumps(basic_metrics, indent=2)}
        
        Please provide:
        1. Assessment of current technical SEO health
        2. Priority technical issues that need immediate attention
        3. Specific recommendations for improving page speed and user experience
        4. Best practices for image optimization and accessibility
        
        Prioritize recommendations by their potential impact on search rankings.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.config.GROQ_MODEL,
                max_tokens=self.config.MAX_TOKENS,
                temperature=self.config.TEMPERATURE
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
            return self._generate_intelligent_technical_recommendations(basic_metrics)
    
    def generate_action_plan(self, analysis_data: Dict) -> str:
        """Generate a prioritized action plan"""
        
        if not self.api_available:
            return self._generate_intelligent_action_plan(analysis_data)
        
        prompt = f"""
        Based on this comprehensive SEO analysis, create a prioritized 30-day action plan:
        
        Analysis Data:
        {json.dumps(analysis_data, indent=2)}
        
        Please provide:
        1. Week 1 priorities (most critical issues)
        2. Week 2-3 priorities (medium impact improvements)
        3. Week 4 priorities (optimization and monitoring)
        4. Success metrics to track progress
        
        Format as a clear, actionable roadmap with specific tasks and expected outcomes.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.config.GROQ_MODEL,
                max_tokens=self.config.MAX_TOKENS,
                temperature=self.config.TEMPERATURE
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
            return self._generate_intelligent_action_plan(analysis_data)
    
    def generate_analytics_insights(self, analytics_analysis: Dict) -> str:
        """Generate insights based on Google Analytics data"""
        
        if not self.api_available:
            return self._generate_intelligent_analytics_insights(analytics_analysis)
        
        prompt = f"""
        As a digital marketing expert, analyze this Google Analytics data and provide strategic insights:
        
        Analytics Analysis:
        {json.dumps(analytics_analysis, indent=2)}
        
        Please provide:
        1. Assessment of overall traffic quality and user engagement
        2. Analysis of organic search performance and SEO effectiveness
        3. Mobile optimization insights based on device usage patterns
        4. Traffic source diversification recommendations
        5. Page performance optimization opportunities
        6. Actionable recommendations to improve key metrics
        
        Focus on SEO-related insights and opportunities for organic growth.
        """
        
        try:
            response = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.config.GROQ_MODEL,
                max_tokens=self.config.MAX_TOKENS,
                temperature=self.config.TEMPERATURE
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"⚠️  Groq API failed, using intelligent fallback: {str(e)}")
            return self._generate_intelligent_analytics_insights(analytics_analysis)
    
    def _generate_intelligent_analytics_insights(self, analytics_analysis: Dict) -> str:
        """Generate intelligent analytics insights based on data patterns"""
        
        traffic_quality = analytics_analysis.get('traffic_quality', {})
        organic_performance = analytics_analysis.get('organic_search_performance', {})
        mobile_data = analytics_analysis.get('mobile_optimization', {})
        page_insights = analytics_analysis.get('page_performance_insights', {})
        
        bounce_rate = traffic_quality.get('bounce_rate', 0)
        quality_score = traffic_quality.get('quality_score', 'unknown')
        organic_percentage = organic_performance.get('organic_percentage', 0)
        mobile_percentage = mobile_data.get('mobile_percentage', 0)
        
        insights = f"""
**Google Analytics Performance Analysis:**

**Traffic Quality Assessment:**
- Overall bounce rate: {bounce_rate:.1%}
- Traffic quality score: {quality_score.title()}
- Average session duration: {traffic_quality.get('avg_session_duration', 0):.1f} seconds
- User engagement level: {'High' if bounce_rate < 0.4 else 'Moderate' if bounce_rate < 0.6 else 'Needs Improvement'}

**Organic Search Performance:**
- Organic traffic share: {organic_percentage:.1f}% of total sessions
- SEO effectiveness: {organic_performance.get('seo_effectiveness', 'Unknown').title()}
- Organic search bounce rate: {organic_performance.get('organic_bounce_rate', 0):.1%}
- Assessment: {'Excellent organic presence' if organic_percentage > 60 else 'Good organic foundation' if organic_percentage > 40 else 'Organic growth opportunity'}

**Mobile Optimization Insights:**
- Mobile traffic share: {mobile_percentage:.1f}% of total sessions
- Mobile-friendliness: {mobile_data.get('mobile_friendly_score', 'Unknown').title()}
- Mobile strategy priority: {'High' if mobile_percentage > 60 else 'Medium' if mobile_percentage > 40 else 'Standard'}

**Page Performance Highlights:**
- Total pages analyzed: {page_insights.get('total_pages_analyzed', 0)}
- High bounce rate pages identified: {len(page_insights.get('high_bounce_rate_pages', []))}
- Top performing pages show strong user engagement

**Strategic Recommendations:**
{chr(10).join(f'- {rec}' for rec in analytics_analysis.get('seo_recommendations', [])[:4])}

**Key Opportunities:**
- {'Focus on mobile optimization due to high mobile traffic' if mobile_percentage > 50 else 'Expand mobile reach and optimization'}
- {'Leverage strong organic performance for content expansion' if organic_percentage > 50 else 'Invest in SEO to increase organic traffic share'}
- {'Optimize high bounce rate pages for better engagement' if len(page_insights.get('high_bounce_rate_pages', [])) > 0 else 'Maintain current page performance levels'}
"""
        return insights
    
    def generate_comprehensive_report(self, seo_data: Dict, analysis_results: Dict) -> Dict:
        """Generate a comprehensive AI-powered SEO report"""
        
        if self.api_available:
            print("Generating AI insights with Groq (Llama)...")
        else:
            print("Generating intelligent SEO insights (fallback mode)...")
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'website_url': seo_data.get('basic_metrics', {}).get('url', 'Unknown'),
            'overall_score': analysis_results.get('overall_score', 0),
            'ai_insights': {}
        }
        
        # Generate different types of insights
        report['ai_insights']['executive_summary'] = self.generate_seo_summary(analysis_results)
        
        # Generate keyword insights using extracted keywords if available
        keyword_analysis = analysis_results.get('keyword_analysis', {})
        extracted_keywords = keyword_analysis.get('top_keywords', [])
        search_console_data = seo_data.get('search_console', [])
        
        if extracted_keywords:
            print(f"📊 Using {len(extracted_keywords)} real extracted keywords for insights...")
            report['ai_insights']['keyword_insights'] = self.generate_keyword_insights(search_console_data, extracted_keywords)
        elif search_console_data:
            print("📊 Using search console data for keyword insights...")
            report['ai_insights']['keyword_insights'] = self.generate_keyword_insights(search_console_data)
        else:
            report['ai_insights']['keyword_insights'] = "No keyword data available for analysis."
        
        # Generate analytics insights if available
        analytics_analysis = analysis_results.get('analytics_analysis', {})
        if analytics_analysis and analytics_analysis.get('status') != 'no_data':
            print("📈 Generating Google Analytics insights...")
            report['ai_insights']['analytics_insights'] = self.generate_analytics_insights(analytics_analysis)
        elif 'analytics_analysis' in analysis_results and analysis_results['analytics_analysis']:
            # Handle fallback analytics data
            print("📈 Generating Google Analytics insights from fallback data...")
            report['ai_insights']['analytics_insights'] = self.generate_analytics_insights(analytics_analysis)
        else:
            report['ai_insights']['analytics_insights'] = "No Google Analytics data available for analysis."
        
        if 'basic_metrics' in seo_data and seo_data['basic_metrics']:
            report['ai_insights']['technical_recommendations'] = self.generate_technical_recommendations(seo_data['basic_metrics'])
        
        report['ai_insights']['action_plan'] = self.generate_action_plan(analysis_results)
        
        # Add raw analysis data for reference
        report['detailed_analysis'] = analysis_results
        
        if self.api_available:
            print("AI insights generated successfully with Groq!")
        else:
            print("Intelligent SEO insights generated successfully!")
        return report
    
    def save_report(self, report: Dict, filename: str = None) -> str:
        """Save the AI report to a file"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.config.REPORTS_OUTPUT_DIR}/ai_seo_report_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        return filename
    
    def generate_markdown_report(self, report: Dict) -> str:
        """Generate a markdown version of the report"""
        
        ai_mode = "Groq (Llama)" if self.api_available else "Intelligent Fallback"
        
        markdown_content = f"""# SEO Analysis Report
        
**Generated:** {report['timestamp']}  
**Website:** {report['website_url']}  
**Overall SEO Score:** {report['overall_score']}/100

## Executive Summary
{report['ai_insights'].get('executive_summary', 'Not available')}

## Keyword Performance Insights
{report['ai_insights'].get('keyword_insights', 'Not available')}

## Google Analytics Insights
{report['ai_insights'].get('analytics_insights', 'Not available')}

## Technical SEO Recommendations
{report['ai_insights'].get('technical_recommendations', 'Not available')}

## 30-Day Action Plan
{report['ai_insights'].get('action_plan', 'Not available')}

---
*Report generated by AI-Powered SEO Automation System using {ai_mode}*
"""
        
        # Save markdown report
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        md_filename = f"{self.config.REPORTS_OUTPUT_DIR}/seo_report_{timestamp}.md"
        
        with open(md_filename, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        return md_filename

if __name__ == "__main__":
    # Test the AI insights generator
    generator = AIInsightsGenerator()
    print("AI Insights Generator with intelligent fallback initialized successfully!")