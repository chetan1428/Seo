#!/usr/bin/env python3
"""
PDF Report Generator for SEO Analysis
Creates professional PDF reports with charts and insights
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black, white, blue, green, red, orange
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.platypus import Image as RLImage
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics import renderPDF
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from datetime import datetime
import json
import os
import io
from typing import Dict, List
from seo_config import Config

class PDFReportGenerator:
    """Generates professional PDF reports for SEO analysis"""
    
    def __init__(self):
        self.config = Config()
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Title'],
            fontSize=24,
            spaceAfter=30,
            textColor=HexColor('#2E86AB'),
            alignment=TA_CENTER
        ))
        
        # Heading style
        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading1'],
            fontSize=16,
            spaceAfter=12,
            spaceBefore=20,
            textColor=HexColor('#2E86AB'),
            borderWidth=1,
            borderColor=HexColor('#2E86AB'),
            borderPadding=5
        ))
        
        # Subheading style
        self.styles.add(ParagraphStyle(
            name='CustomSubheading',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=8,
            spaceBefore=15,
            textColor=HexColor('#A23B72')
        ))
        
        # Body text with better spacing
        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=8,
            alignment=TA_JUSTIFY,
            leftIndent=10
        ))
        
        # Bullet points
        self.styles.add(ParagraphStyle(
            name='BulletPoint',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=4,
            leftIndent=20,
            bulletIndent=10
        ))
    
    def _create_header_footer(self, canvas, doc):
        """Add header and footer to each page"""
        canvas.saveState()
        
        # Header
        canvas.setFont('Helvetica-Bold', 10)
        canvas.setFillColor(HexColor('#2E86AB'))
        canvas.drawString(50, letter[1] - 50, "SEO Analysis Report")
        canvas.drawString(letter[0] - 150, letter[1] - 50, f"Generated: {datetime.now().strftime('%Y-%m-%d')}")
        
        # Header line
        canvas.setStrokeColor(HexColor('#2E86AB'))
        canvas.line(50, letter[1] - 60, letter[0] - 50, letter[1] - 60)
        
        # Footer
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(black)
        canvas.drawString(letter[0] / 2 - 20, 30, f"Page {doc.page}")
        canvas.drawString(50, 30, "AI-Powered SEO Automation System")
        
        canvas.restoreState()
    
    def _create_score_gauge(self, score: int) -> str:
        """Create a visual score gauge and return the image path"""
        fig, ax = plt.subplots(figsize=(6, 3))
        
        # Create gauge background
        theta = [i * 3.6 for i in range(101)]  # 0 to 360 degrees
        colors = ['red' if i < 40 else 'orange' if i < 70 else 'green' for i in range(101)]
        
        # Draw gauge
        for i, (angle, color) in enumerate(zip(theta, colors)):
            if i <= score:
                ax.add_patch(patches.Wedge((0, 0), 1, angle - 1.8, angle + 1.8, 
                                         facecolor=color, alpha=0.7))
        
        # Add score text
        ax.text(0, -0.3, f'{score}/100', ha='center', va='center', 
                fontsize=20, fontweight='bold')
        ax.text(0, -0.5, 'SEO Score', ha='center', va='center', 
                fontsize=12, color='gray')
        
        # Styling
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-0.7, 1.2)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Save to temporary file
        temp_path = f"{self.config.REPORTS_OUTPUT_DIR}/temp_gauge.png"
        plt.savefig(temp_path, dpi=150, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        plt.close()
        
        return temp_path
    
    def _create_keyword_chart(self, search_data: List[Dict]) -> str:
        """Create keyword performance chart"""
        if not search_data:
            return None
        
        # Get top 8 keywords by clicks
        top_keywords = sorted(search_data, key=lambda x: x['clicks'], reverse=True)[:8]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Clicks chart
        keywords = [k['keyword'][:15] + '...' if len(k['keyword']) > 15 else k['keyword'] 
                   for k in top_keywords]
        clicks = [k['clicks'] for k in top_keywords]
        
        bars1 = ax1.bar(range(len(keywords)), clicks, color='#2E86AB', alpha=0.7)
        ax1.set_title('Top Keywords by Clicks', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Keywords')
        ax1.set_ylabel('Clicks')
        ax1.set_xticks(range(len(keywords)))
        ax1.set_xticklabels(keywords, rotation=45, ha='right')
        
        # Add value labels on bars
        for bar, value in zip(bars1, clicks):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                    str(value), ha='center', va='bottom', fontsize=9)
        
        # CTR vs Position scatter plot
        positions = [k['position'] for k in search_data]
        ctrs = [k['ctr'] for k in search_data]
        
        scatter = ax2.scatter(positions, ctrs, c='#A23B72', alpha=0.6, s=60)
        ax2.set_title('CTR vs Average Position', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Average Position')
        ax2.set_ylabel('CTR (%)')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save chart
        temp_path = f"{self.config.REPORTS_OUTPUT_DIR}/temp_keywords.png"
        plt.savefig(temp_path, dpi=150, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        plt.close()
        
        return temp_path
    
    def _clean_text_for_pdf(self, text: str) -> str:
        """Clean text content for PDF generation by removing problematic HTML/markdown"""
        if not text:
            return ""
        
        # Remove HTML tags that cause issues
        import re
        
        # Remove <br> tags and replace with line breaks
        text = re.sub(r'<br\s*/?>', '\n', text)
        
        # Remove other HTML tags but keep content
        text = re.sub(r'<[^>]+>', '', text)
        
        # Clean up markdown-style formatting
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)  # Remove bold markdown
        text = re.sub(r'\*(.*?)\*', r'\1', text)      # Remove italic markdown
        text = re.sub(r'`(.*?)`', r'\1', text)        # Remove code markdown
        
        # Remove table formatting
        text = re.sub(r'\|.*?\|', '', text)           # Remove table rows
        text = re.sub(r'[-=]{3,}', '', text)          # Remove table separators
        
        # Clean up multiple newlines and spaces
        text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)  # Max 2 consecutive newlines
        text = re.sub(r'[ \t]+', ' ', text)           # Multiple spaces to single
        
        # Remove special characters that cause issues
        text = text.replace('•', '-')                 # Replace bullets
        text = text.replace('→', '->')                # Replace arrows
        text = text.replace('↓', 'down')              # Replace down arrow
        text = text.replace('✅', '[OK]')             # Replace checkmarks
        text = text.replace('⚠️', '[WARNING]')        # Replace warnings
        text = text.replace('📊', '[DATA]')           # Replace chart emoji
        text = text.replace('📈', '[GROWTH]')         # Replace growth emoji
        text = text.replace('🎯', '[TARGET]')         # Replace target emoji
        
        # Remove any remaining problematic characters
        text = re.sub(r'[^\w\s\-.,;:!?()\[\]{}/@#$%^&*+=<>"\'\n]', '', text)
        
        return text.strip()
    
    def _create_summary_table(self, analysis_data: Dict) -> Table:
        """Create summary statistics table"""
        search_summary = analysis_data.get('search_console_analysis', {}).get('summary', {})
        
        data = [
            ['Metric', 'Value', 'Status'],
            ['Total Impressions', f"{search_summary.get('total_impressions', 0):,}", '📊'],
            ['Total Clicks', f"{search_summary.get('total_clicks', 0):,}", '👆'],
            ['Average CTR', f"{search_summary.get('average_ctr', 0):.2f}%", '📈'],
            ['Average Position', f"{search_summary.get('average_position', 0):.1f}", '🎯'],
            ['Overall SEO Score', f"{analysis_data.get('overall_score', 0)}/100", '⭐']
        ]
        
        table = Table(data, colWidths=[2*inch, 1.5*inch, 0.8*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#2E86AB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), HexColor('#F8F9FA')),
            ('GRID', (0, 0), (-1, -1), 1, black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#F8F9FA')])
        ]))
        
        return table
    
    def _create_recommendations_table(self, recommendations: List[str]) -> Table:
        """Create recommendations table"""
        data = [['Priority', 'Recommendation']]
        
        for i, rec in enumerate(recommendations[:5], 1):
            priority = '🔴 High' if i <= 2 else '🟡 Medium'
            data.append([priority, rec])
        
        table = Table(data, colWidths=[1.2*inch, 5*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), HexColor('#A23B72')),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('ALIGN', (0, 0), (0, -1), 'CENTER'),
            ('ALIGN', (1, 0), (1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), HexColor('#F8F9FA')),
            ('GRID', (0, 0), (-1, -1), 1, black),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, HexColor('#F8F9FA')])
        ]))
        
        return table
    
    def generate_pdf_report(self, report_data: Dict, filename: str = None) -> str:
        """Generate comprehensive PDF report"""
        
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.config.REPORTS_OUTPUT_DIR}/seo_report_{timestamp}.pdf"
        
        # Create PDF document
        doc = SimpleDocTemplate(filename, pagesize=letter, 
                              rightMargin=50, leftMargin=50,
                              topMargin=80, bottomMargin=50)
        
        # Build story (content)
        story = []
        
        # Title page
        story.append(Paragraph("SEO Analysis Report", self.styles['CustomTitle']))
        story.append(Spacer(1, 20))
        
        # Website info
        website_url = report_data.get('website_url', 'Unknown')
        story.append(Paragraph(f"<b>Website:</b> {website_url}", self.styles['CustomBody']))
        story.append(Paragraph(f"<b>Generated:</b> {report_data.get('timestamp', 'Unknown')}", self.styles['CustomBody']))
        story.append(Spacer(1, 30))
        
        # SEO Score Gauge
        score = report_data.get('overall_score', 0)
        gauge_path = self._create_score_gauge(score)
        if os.path.exists(gauge_path):
            story.append(RLImage(gauge_path, width=4*inch, height=2*inch))
            story.append(Spacer(1, 20))
        
        # Summary table
        if 'detailed_analysis' in report_data:
            story.append(Paragraph("Performance Summary", self.styles['CustomHeading']))
            summary_table = self._create_summary_table(report_data['detailed_analysis'])
            story.append(summary_table)
            story.append(Spacer(1, 20))
        
        # Executive Summary
        if 'ai_insights' in report_data and 'executive_summary' in report_data['ai_insights']:
            story.append(Paragraph("Executive Summary", self.styles['CustomHeading']))
            exec_summary = report_data['ai_insights']['executive_summary']
            # Clean and split into paragraphs
            clean_summary = self._clean_text_for_pdf(exec_summary)
            paragraphs = clean_summary.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), self.styles['CustomBody']))
            story.append(Spacer(1, 20))
        
        # Page break
        story.append(PageBreak())
        
        # Keyword Performance Chart
        if 'search_console' in report_data.get('detailed_analysis', {}):
            search_data = report_data['detailed_analysis'].get('search_console_analysis', {})
            if search_data:
                story.append(Paragraph("Keyword Performance Analysis", self.styles['CustomHeading']))
                
                # Create and add chart
                chart_path = self._create_keyword_chart(report_data.get('detailed_analysis', {}).get('search_console', []))
                if chart_path and os.path.exists(chart_path):
                    story.append(RLImage(chart_path, width=6*inch, height=2.5*inch))
                    story.append(Spacer(1, 20))
        
        # Keyword Insights
        if 'ai_insights' in report_data and 'keyword_insights' in report_data['ai_insights']:
            story.append(Paragraph("Keyword Strategy Insights", self.styles['CustomSubheading']))
            keyword_insights = report_data['ai_insights']['keyword_insights']
            clean_insights = self._clean_text_for_pdf(keyword_insights)
            paragraphs = clean_insights.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), self.styles['CustomBody']))
            story.append(Spacer(1, 20))
        
        # Google Analytics Insights
        if 'ai_insights' in report_data and 'analytics_insights' in report_data['ai_insights']:
            story.append(Paragraph("Google Analytics Insights", self.styles['CustomSubheading']))
            analytics_insights = report_data['ai_insights']['analytics_insights']
            clean_insights = self._clean_text_for_pdf(analytics_insights)
            paragraphs = clean_insights.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), self.styles['CustomBody']))
            story.append(Spacer(1, 20))
        
        # Technical Recommendations
        if 'ai_insights' in report_data and 'technical_recommendations' in report_data['ai_insights']:
            story.append(Paragraph("Technical SEO Recommendations", self.styles['CustomHeading']))
            tech_recs = report_data['ai_insights']['technical_recommendations']
            clean_recs = self._clean_text_for_pdf(tech_recs)
            paragraphs = clean_recs.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), self.styles['CustomBody']))
            story.append(Spacer(1, 20))
        
        # Priority Recommendations Table
        if 'detailed_analysis' in report_data and 'priority_recommendations' in report_data['detailed_analysis']:
            story.append(Paragraph("Priority Action Items", self.styles['CustomHeading']))
            recs_table = self._create_recommendations_table(report_data['detailed_analysis']['priority_recommendations'])
            story.append(recs_table)
            story.append(Spacer(1, 20))
        
        # Page break
        story.append(PageBreak())
        
        # Action Plan
        if 'ai_insights' in report_data and 'action_plan' in report_data['ai_insights']:
            story.append(Paragraph("30-Day Action Plan", self.styles['CustomHeading']))
            action_plan = report_data['ai_insights']['action_plan']
            clean_plan = self._clean_text_for_pdf(action_plan)
            paragraphs = clean_plan.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para.strip(), self.styles['CustomBody']))
            story.append(Spacer(1, 20))
        
        # Footer note
        story.append(Spacer(1, 30))
        story.append(Paragraph("This report was generated by the AI-Powered SEO Automation System. "
                              "For questions or support, please contact your SEO team.", 
                              self.styles['CustomBody']))
        
        # Build PDF
        doc.build(story, onFirstPage=self._create_header_footer, 
                 onLaterPages=self._create_header_footer)
        
        # Clean up temporary files
        temp_files = [gauge_path]
        chart_path = f"{self.config.REPORTS_OUTPUT_DIR}/temp_keywords.png"
        if os.path.exists(chart_path):
            temp_files.append(chart_path)
        
        for temp_file in temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except:
                pass  # Ignore cleanup errors
        
        return filename

if __name__ == "__main__":
    # Test the PDF generator
    generator = PDFReportGenerator()
    print("PDF Report Generator initialized successfully!")