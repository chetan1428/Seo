#!/usr/bin/env python3
"""
AI-Powered SEO Automation Workflow
Main orchestration script that coordinates data collection, analysis, and AI insights generation
"""

import sys
import json
from datetime import datetime
from typing import Dict
from seo_config import Config
from seo_data_collector import SEODataCollector
from seo_analyzer import SEOAnalyzer
from ai_insights_generator import AIInsightsGenerator
from pdf_report_generator import PDFReportGenerator
from keyword_extractor import KeywordExtractor
from google_analytics_collector import GoogleAnalyticsCollector

class SEOAutomationWorkflow:
    """Main workflow orchestrator"""
    
    def __init__(self):
        self.config = Config()
        self.collector = SEODataCollector()
        self.analyzer = SEOAnalyzer()
        self.ai_generator = AIInsightsGenerator()
        self.pdf_generator = PDFReportGenerator()
        self.keyword_extractor = KeywordExtractor()
        self.analytics_collector = GoogleAnalyticsCollector()
    
    def run_full_workflow(self, target_url: str = None) -> Dict:
        """Run the complete SEO automation workflow"""
        
        if not target_url:
            target_url = self.config.DEFAULT_WEBSITE
        
        print("=" * 60)
        print("🚀 AI-Powered SEO Automation Workflow")
        print("=" * 60)
        print(f"Target URL: {target_url}")
        print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        try:
            # Step 1: Data Collection
            print("📊 Step 1: Collecting SEO Data...")
            seo_data = self.collector.collect_all_data(target_url)
            print("✅ Data collection completed")
            print()
            
            # Step 2: Extract Keywords and Store in Google Sheets
            print("🔍 Step 2: Extracting Keywords and Storing in Google Sheets...")
            keyword_result = self.keyword_extractor.extract_and_store_keywords(target_url)
            self._last_keyword_result = keyword_result  # Store for display in summary
            
            if keyword_result['status'] == 'success':
                print(f"✅ Keywords extracted: {keyword_result['keywords_count']} keywords, {keyword_result['phrases_count']} phrases")
                if keyword_result['sheet_url']:
                    print(f"📊 Google Sheet: {keyword_result['sheet_url']}")
                else:
                    print("💾 Keywords saved locally (Google Sheets not configured)")
            else:
                print(f"⚠️  Keyword extraction failed: {keyword_result.get('message', 'Unknown error')}")
            print()
            
            # Step 3: Collect Google Analytics Data
            print("� Step 3: Collecting Google Analytics Data...")
            analytics_data = self.analytics_collector.collect_basic_traffic_data()
            
            if analytics_data.get('data_source') != 'fallback_simulation':
                print("✅ Google Analytics data collected successfully")
            else:
                print("💾 Using fallback analytics data (Google Analytics not configured)")
            print()
            
            # Step 4: Analyze SEO Data (including keywords and analytics)
            print("� Step 4: Analyzing SEO Data with Keywords and Analytics...")
            
            # Load keywords data if available
            keywords_data = None
            if keyword_result['status'] == 'success':
                try:
                    with open(keyword_result['local_file'], 'r') as f:
                        keyword_file_data = json.load(f)
                        keywords_data = keyword_file_data.get('keywords', [])
                        print(f"📊 Loaded {len(keywords_data)} keywords for analysis")
                except Exception as e:
                    print(f"⚠️  Could not load keywords for analysis: {str(e)}")
            
            analysis_results = self.analyzer.analyze_all_data(seo_data, keywords_data, analytics_data)
            print("✅ Data analysis completed")
            print()
            
            # Step 5: AI Insights Generation
            print("🤖 Step 5: Generating AI Insights...")
            ai_report = self.ai_generator.generate_comprehensive_report(seo_data, analysis_results)
            print("✅ AI insights generated")
            print()
            
            # Step 6: Save Reports
            print("💾 Step 6: Saving Reports...")
            
            # Step 6: Save Reports
            print("💾 Step 6: Saving Reports...")
            
            # Save JSON report
            json_report_path = self.ai_generator.save_report(ai_report)
            print(f"📄 JSON report saved: {json_report_path}")
            
            # Save Markdown report
            md_report_path = self.ai_generator.generate_markdown_report(ai_report)
            print(f"📝 Markdown report saved: {md_report_path}")
            
            # Save PDF report
            try:
                pdf_report_path = self.pdf_generator.generate_pdf_report(ai_report)
                print(f"📋 PDF report saved: {pdf_report_path}")
            except Exception as e:
                print(f"⚠️  PDF generation failed: {str(e)}")
                pdf_report_path = None
            
            print()
            print("=" * 60)
            print("🎉 SEO Automation Workflow Completed Successfully!")
            print("=" * 60)
            
            # Display summary
            self._display_summary(ai_report)
            
            return {
                'status': 'success',
                'json_report': json_report_path,
                'markdown_report': md_report_path,
                'pdf_report': pdf_report_path,
                'keyword_result': keyword_result,
                'ai_report': ai_report
            }
            
        except Exception as e:
            print(f"❌ Error in workflow: {str(e)}")
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def _display_summary(self, ai_report: Dict):
        """Display a summary of the results"""
        print(f"🌐 Website: {ai_report['website_url']}")
        print(f"📈 Overall SEO Score: {ai_report['overall_score']}/100")
        print()
        
        # Display key insights
        if 'detailed_analysis' in ai_report:
            analysis = ai_report['detailed_analysis']
            
            # Search console summary
            if 'search_console_analysis' in analysis and analysis['search_console_analysis']:
                sc_summary = analysis['search_console_analysis'].get('summary', {})
                print("🔍 Search Performance Summary:")
                print(f"   • Total Impressions: {sc_summary.get('total_impressions', 0):,}")
                print(f"   • Total Clicks: {sc_summary.get('total_clicks', 0):,}")
                print(f"   • Average CTR: {sc_summary.get('average_ctr', 0):.2f}%")
                print(f"   • Average Position: {sc_summary.get('average_position', 0):.1f}")
                print()
            
            # Priority recommendations
            if 'priority_recommendations' in analysis:
                print("🎯 Top Priority Recommendations:")
                for i, rec in enumerate(analysis['priority_recommendations'][:3], 1):
                    print(f"   {i}. {rec}")
                print()
        
        print("📋 Check the generated reports for detailed AI insights and action plans!")
        
        # Display keyword extraction results if available
        if hasattr(self, '_last_keyword_result') and self._last_keyword_result['status'] == 'success':
            kr = self._last_keyword_result
            print()
            print("🔍 Keyword Extraction Results:")
            print(f"   • Keywords found: {kr['keywords_count']}")
            print(f"   • Phrases found: {kr['phrases_count']}")
            print(f"   • Top keywords: {', '.join(kr['top_keywords'][:5])}")
            if kr['sheet_url']:
                print(f"   • Google Sheet: {kr['sheet_url']}")
            print(f"   • Local file: {kr['local_file']}")

def main():
    """Main entry point"""
    
    # Check if URL is provided as command line argument
    target_url = None
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    
    # Initialize and run workflow
    workflow = SEOAutomationWorkflow()
    result = workflow.run_full_workflow(target_url)
    
    if result['status'] == 'success':
        print(f"\n📁 Reports saved in: {Config().REPORTS_OUTPUT_DIR}/")
        sys.exit(0)
    else:
        print(f"\n❌ Workflow failed: {result['error']}")
        sys.exit(1)

if __name__ == "__main__":
    main()