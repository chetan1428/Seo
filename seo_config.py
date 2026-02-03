import os
from dotenv import load_dotenv

# Force reload environment variables
load_dotenv(override=True)

class Config:
    # Groq API Configuration
    GROQ_API_KEY = os.getenv('GROQ_API_KEY')
    
    # Google Sheets Configuration
    GOOGLE_SHEETS_CREDENTIALS = os.getenv('GOOGLE_SHEETS_CREDENTIALS', 'credentials.json')
    
    # Google Analytics Configuration
    GOOGLE_ANALYTICS_CREDENTIALS = os.getenv('GOOGLE_ANALYTICS_CREDENTIALS', 'ga_credentials.json')
    GOOGLE_ANALYTICS_PROPERTY_ID = os.getenv('GOOGLE_ANALYTICS_PROPERTY_ID', '')
    GOOGLE_ANALYTICS_SCOPE = ['https://www.googleapis.com/auth/analytics.readonly']
    
    # Analytics data collection settings
    ANALYTICS_DAYS_BACK = int(os.getenv('ANALYTICS_DAYS_BACK', '30'))
    ANALYTICS_MAX_RESULTS = int(os.getenv('ANALYTICS_MAX_RESULTS', '100'))
    
    # SEO Data Configuration
    DEFAULT_WEBSITE = "https://example.com"
    DATA_OUTPUT_DIR = "data"
    REPORTS_OUTPUT_DIR = "reports"
    
    # Analysis Configuration
    TOP_KEYWORDS_LIMIT = 20
    ANALYSIS_PERIOD_DAYS = 30
    
    # LLM Configuration
    GROQ_MODEL = "openai/gpt-oss-120b"
    MAX_TOKENS = 1000
    TEMPERATURE = 0.3

# Test if the class is created
if __name__ == "__main__":
    c = Config()
    print(f"Config loaded successfully. GA Property ID: {c.GOOGLE_ANALYTICS_PROPERTY_ID}")