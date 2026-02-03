#!/usr/bin/env python3
"""
Keyword Extractor and Google Sheets Integration
Extracts keywords from website content and stores them in Google Sheets
"""

import re
import requests
from bs4 import BeautifulSoup
from collections import Counter
from typing import Dict, List, Tuple
import gspread
from google.oauth2.service_account import Credentials
import json
from datetime import datetime
from seo_config import Config

class KeywordExtractor:
    """Extracts keywords from website content and manages Google Sheets storage"""
    
    def __init__(self):
        self.config = Config()
        self.common_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
            'by', 'from', 'up', 'about', 'into', 'through', 'during', 'before', 'after',
            'above', 'below', 'between', 'among', 'is', 'are', 'was', 'were', 'be', 'been',
            'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those',
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them',
            'my', 'your', 'his', 'her', 'its', 'our', 'their', 'what', 'which', 'who',
            'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more',
            'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same',
            'so', 'than', 'too', 'very', 'just', 'now', 'here', 'there', 'then'
        }
    
    def extract_text_from_url(self, url: str) -> str:
        """Extract text content from a webpage"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text from important SEO elements
            text_sources = []
            
            # Title
            title = soup.find('title')
            if title:
                text_sources.append(title.get_text())
            
            # Meta description
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if meta_desc:
                text_sources.append(meta_desc.get('content', ''))
            
            # Headings (H1-H3)
            for heading in soup.find_all(['h1', 'h2', 'h3']):
                text_sources.append(heading.get_text())
            
            # Main content (paragraphs, divs with content)
            for element in soup.find_all(['p', 'div', 'article', 'section']):
                text = element.get_text()
                if len(text.strip()) > 50:  # Only substantial content
                    text_sources.append(text)
            
            # Alt text from images
            for img in soup.find_all('img'):
                alt_text = img.get('alt', '')
                if alt_text:
                    text_sources.append(alt_text)
            
            return ' '.join(text_sources)
            
        except Exception as e:
            print(f"Error extracting text from {url}: {str(e)}")
            return ""
    
    def clean_and_tokenize(self, text: str) -> List[str]:
        """Clean text and extract meaningful tokens"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and numbers, keep only letters and spaces
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Split into words
        words = text.split()
        
        # Filter out common words and short words
        meaningful_words = [
            word for word in words 
            if len(word) > 2 and word not in self.common_words
        ]
        
        return meaningful_words
    
    def extract_keywords(self, url: str, top_n: int = 50) -> List[Dict]:
        """Extract top keywords from a website"""
        print(f"🔍 Extracting keywords from: {url}")
        
        # Extract text content
        text_content = self.extract_text_from_url(url)
        
        if not text_content:
            print("⚠️  No content extracted from the website")
            return []
        
        # Clean and tokenize
        words = self.clean_and_tokenize(text_content)
        
        if not words:
            print("⚠️  No meaningful words found")
            return []
        
        # Count word frequencies
        word_counts = Counter(words)
        
        # Get top keywords
        top_keywords = word_counts.most_common(top_n)
        
        # Format as list of dictionaries
        keywords_data = []
        for i, (keyword, frequency) in enumerate(top_keywords, 1):
            keywords_data.append({
                'rank': i,
                'keyword': keyword,
                'frequency': frequency,
                'url': url,
                'extracted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        print(f"✅ Extracted {len(keywords_data)} keywords")
        return keywords_data
    
    def extract_phrases(self, url: str, phrase_length: int = 2, top_n: int = 25) -> List[Dict]:
        """Extract top keyword phrases (2-3 words) from a website"""
        print(f"🔍 Extracting {phrase_length}-word phrases from: {url}")
        
        # Extract text content
        text_content = self.extract_text_from_url(url)
        
        if not text_content:
            return []
        
        # Clean text but keep sentence structure
        text = text_content.lower()
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text)  # Multiple spaces to single space
        
        words = text.split()
        
        # Filter meaningful words
        meaningful_words = [
            word for word in words 
            if len(word) > 2 and word not in self.common_words
        ]
        
        # Extract phrases
        phrases = []
        for i in range(len(meaningful_words) - phrase_length + 1):
            phrase = ' '.join(meaningful_words[i:i + phrase_length])
            phrases.append(phrase)
        
        # Count phrase frequencies
        phrase_counts = Counter(phrases)
        top_phrases = phrase_counts.most_common(top_n)
        
        # Format as list of dictionaries
        phrases_data = []
        for i, (phrase, frequency) in enumerate(top_phrases, 1):
            phrases_data.append({
                'rank': i,
                'phrase': phrase,
                'frequency': frequency,
                'word_count': phrase_length,
                'url': url,
                'extracted_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        print(f"✅ Extracted {len(phrases_data)} phrases")
        return phrases_data
    
    def setup_google_sheets(self, credentials_file: str = None) -> gspread.Client:
        """Setup Google Sheets client"""
        try:
            if not credentials_file:
                credentials_file = self.config.GOOGLE_SHEETS_CREDENTIALS
            
            # Define the scope
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            
            # Load credentials
            creds = Credentials.from_service_account_file(credentials_file, scopes=scope)
            client = gspread.authorize(creds)
            
            print("✅ Google Sheets client initialized")
            return client
            
        except Exception as e:
            print(f"⚠️  Google Sheets setup failed: {str(e)}")
            print("💡 To use Google Sheets integration:")
            print("   1. Create a Google Cloud project")
            print("   2. Enable Google Sheets API")
            print("   3. Create service account credentials")
            print("   4. Download JSON credentials file")
            print("   5. Update GOOGLE_SHEETS_CREDENTIALS in config")
            return None
    
    def create_or_update_sheet(self, client: gspread.Client, sheet_name: str, keywords_data: List[Dict], phrases_data: List[Dict] = None) -> str:
        """Create or update Google Sheet with keyword data"""
        try:
            # Try to open existing sheet
            try:
                sheet = client.open(sheet_name)
                print(f"📊 Opened existing sheet: {sheet_name}")
            except gspread.SpreadsheetNotFound:
                # Create new sheet
                sheet = client.create(sheet_name)
                print(f"📊 Created new sheet: {sheet_name}")
            
            # Clear existing data and set up headers
            worksheet = sheet.sheet1
            worksheet.clear()
            
            # Keywords section
            headers = ['Rank', 'Keyword', 'Frequency', 'URL', 'Extracted At']
            worksheet.append_row(headers)
            
            # Add keywords data
            for keyword_data in keywords_data:
                row = [
                    keyword_data['rank'],
                    keyword_data['keyword'],
                    keyword_data['frequency'],
                    keyword_data['url'],
                    keyword_data['extracted_at']
                ]
                worksheet.append_row(row)
            
            # Add phrases section if available
            if phrases_data:
                # Add separator
                worksheet.append_row([''])
                worksheet.append_row(['KEYWORD PHRASES'])
                
                # Phrases headers
                phrase_headers = ['Rank', 'Phrase', 'Frequency', 'Word Count', 'URL', 'Extracted At']
                worksheet.append_row(phrase_headers)
                
                # Add phrases data
                for phrase_data in phrases_data:
                    row = [
                        phrase_data['rank'],
                        phrase_data['phrase'],
                        phrase_data['frequency'],
                        phrase_data['word_count'],
                        phrase_data['url'],
                        phrase_data['extracted_at']
                    ]
                    worksheet.append_row(row)
            
            # Format the sheet
            self._format_sheet(worksheet, len(keywords_data))
            
            sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet.id}"
            print(f"✅ Sheet updated successfully: {sheet_url}")
            return sheet_url
            
        except Exception as e:
            print(f"❌ Error updating Google Sheet: {str(e)}")
            return None
    
    def _format_sheet(self, worksheet, keywords_count: int):
        """Apply basic formatting to the sheet"""
        try:
            # Format headers
            worksheet.format('A1:E1', {
                'backgroundColor': {'red': 0.2, 'green': 0.5, 'blue': 0.7},
                'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}}
            })
            
            # Format phrases header if exists
            phrases_header_row = keywords_count + 3
            if worksheet.row_count > phrases_header_row:
                worksheet.format(f'A{phrases_header_row}:F{phrases_header_row}', {
                    'backgroundColor': {'red': 0.7, 'green': 0.5, 'blue': 0.2},
                    'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}}
                })
            
        except Exception as e:
            print(f"⚠️  Sheet formatting failed: {str(e)}")
    
    def save_keywords_locally(self, keywords_data: List[Dict], phrases_data: List[Dict] = None, filename: str = None) -> str:
        """Save keywords data to local JSON file"""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{self.config.DATA_OUTPUT_DIR}/keywords_{timestamp}.json"
        
        data = {
            'keywords': keywords_data,
            'phrases': phrases_data or [],
            'extracted_at': datetime.now().isoformat(),
            'total_keywords': len(keywords_data),
            'total_phrases': len(phrases_data) if phrases_data else 0
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"💾 Keywords saved locally: {filename}")
        return filename
    
    def extract_and_store_keywords(self, url: str, sheet_name: str = None, credentials_file: str = None) -> Dict:
        """Complete workflow: extract keywords and store in Google Sheets"""
        
        if not sheet_name:
            # Generate sheet name from URL
            domain = url.replace('https://', '').replace('http://', '').replace('www.', '').split('/')[0]
            sheet_name = f"SEO_Keywords_{domain}_{datetime.now().strftime('%Y%m%d')}"
        
        print("🚀 Starting keyword extraction and Google Sheets integration...")
        print(f"📊 Target URL: {url}")
        print(f"📋 Sheet Name: {sheet_name}")
        
        # Extract keywords and phrases
        keywords_data = self.extract_keywords(url, top_n=50)
        phrases_data = self.extract_phrases(url, phrase_length=2, top_n=25)
        
        if not keywords_data:
            return {'status': 'error', 'message': 'No keywords extracted'}
        
        # Save locally
        local_file = self.save_keywords_locally(keywords_data, phrases_data)
        
        # Try to save to Google Sheets
        sheet_url = None
        client = self.setup_google_sheets(credentials_file)
        
        if client:
            sheet_url = self.create_or_update_sheet(client, sheet_name, keywords_data, phrases_data)
        
        result = {
            'status': 'success',
            'url': url,
            'keywords_count': len(keywords_data),
            'phrases_count': len(phrases_data),
            'local_file': local_file,
            'sheet_url': sheet_url,
            'sheet_name': sheet_name,
            'top_keywords': [k['keyword'] for k in keywords_data[:10]]
        }
        
        return result

if __name__ == "__main__":
    # Test the keyword extractor
    extractor = KeywordExtractor()
    result = extractor.extract_and_store_keywords("https://example.com")
    print(f"Result: {result}")