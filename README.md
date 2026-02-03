# 🚀 AI-Powered SEO Automation System

A comprehensive Python-based SEO automation system that collects SEO data, extracts real keywords, analyzes Google Analytics traffic, and generates AI-powered insights using Groq API with fast Llama models.

## ✨ Features

- 🔍 **Comprehensive SEO Data Collection**: Web scraping, search console simulation, and technical SEO analysis
- 🎯 **Real Keyword Extraction**: Extracts actual keywords from website content with frequency analysis
- � **Google Analytics Integration**: Traffic analysis, user behavior insights, and performance metrics
- 📈 **Google Sheets Integration**: Automatic keyword storage and sharing capabilities
- 🤖 **AI-Powered Analysis**: Uses Groq API with fast Llama models for intelligent insights
- 📋 **Multi-Format Reports**: Professional JSON, Markdown, and PDF reports with visualizations
- � **Intelligent Fallbacks**: Works seamlessly even when APIs are unavsailable
- ⚡ **End-to-End Automation**: Complete workflow with minimal manual input
- 🎨 **Professional PDF Reports**: Beautiful, formatted reports with charts and visual elements

## 📁 Project Structure

```
├── main.py                         # Main workflow orchestrator
├── demo_main.py                    # Demo version (works without API keys)
├── seo_config.py                   # Configuration settings
├── seo_data_collector.py           # SEO data collection module
├── seo_analyzer.py                 # Comprehensive data analysis
├── keyword_extractor.py            # Real keyword extraction with Google Sheets
├── google_analytics_collector.py   # Google Analytics 4 integration
├── ai_insights_generator.py        # AI insights with Groq API
├── pdf_report_generator.py         # Professional PDF report generation
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── data/                          # Collected SEO data (auto-created)
└── reports/                       # Generated reports (auto-created)
```

## 🛠️ Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Get your Groq API key:
   - Go to [Groq Console](https://console.groq.com)
   - Create a new API key (free tier available)
   - Add it to your `.env` file:
     ```
     GROQ_API_KEY=your_groq_api_key_here
     ```

### 3. Optional: Google Analytics Integration

To enable Google Analytics data collection:

1. **Create Google Cloud Project**:
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create a new project or select existing one

2. **Enable Google Analytics Data API**:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Analytics Data API"
   - Click "Enable"

3. **Create Service Account**:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "Service Account"
   - Fill in service account details
   - Download the JSON credentials file

4. **Configure Analytics**:
   - Rename credentials file to `ga_credentials.json`
   - Place it in your project root directory
   - Add your GA4 Property ID to `.env`:
     ```
     GOOGLE_ANALYTICS_PROPERTY_ID=123456789
     GOOGLE_ANALYTICS_CREDENTIALS=ga_credentials.json
     ```

5. **Grant Access**:
   - In Google Analytics, go to Admin > Property > Property Access Management
   - Add the service account email as a Viewer

### 4. Optional: Google Sheets Integration

For keyword storage in Google Sheets:

1. **Enable Google Sheets API** in Google Cloud Console
2. **Use the same service account** from Analytics setup
3. **Add credentials path** to `.env`:
   ```
   GOOGLE_SHEETS_CREDENTIALS=ga_credentials.json
   ```

### 5. Run the System

#### Basic Usage (uses default example.com):
```bash
python main.py
```

#### Analyze a specific website:
```bash
python main.py https://your-website.com
```

#### Demo mode (no API keys required):
```bash
python demo_main.py https://your-website.com
```

## 🔄 How It Works

### Step 1: SEO Data Collection (`seo_data_collector.py`)
- Scrapes comprehensive SEO metrics from target website
- Analyzes title tags, meta descriptions, heading structure
- Collects technical metrics like page size, load time, and image optimization
- Simulates Google Search Console data for demonstration

### Step 2: Real Keyword Extraction (`keyword_extractor.py`)
- Extracts actual keywords and phrases from website content
- Analyzes keyword frequency and relevance
- Stores keywords locally as JSON
- Optionally syncs to Google Sheets for team collaboration

### Step 3: Google Analytics Data Collection (`google_analytics_collector.py`)
- Collects traffic metrics from Google Analytics 4
- Analyzes user behavior, bounce rates, and session data
- Provides mobile vs desktop usage insights
- Includes traffic source analysis and geographic data
- Falls back to realistic simulated data when GA is not configured

### Step 4: Comprehensive Analysis (`seo_analyzer.py`)
- Analyzes all collected data against SEO best practices
- Performs keyword density and relevance analysis
- Evaluates traffic quality and user engagement
- Identifies technical issues and optimization opportunities
- Calculates overall SEO health score (0-100)

### Step 5: AI-Powered Insights (`ai_insights_generator.py`)
- Uses Groq API with fast Llama models for intelligent analysis
- Generates executive summaries and strategic insights
- Creates keyword-specific recommendations based on real extracted data
- Provides Google Analytics insights and user behavior analysis
- Produces prioritized 30-day action plans
- Includes intelligent fallback mode when API is unavailable

### Step 6: Professional Report Generation
- **JSON Report**: Detailed technical data and analysis results
- **Markdown Report**: Human-readable insights and recommendations
- **PDF Report**: Professional, formatted report with charts and visual elements

## 📊 Sample Output

The system generates comprehensive reports including:

### Executive Summary
- AI-generated overview of SEO performance
- Overall SEO score with detailed breakdown
- Key strengths and areas for improvement

### Real Keyword Analysis
- Actual keywords extracted from website content
- Keyword frequency analysis and density recommendations
- Content strategy insights based on real data
- Long-tail keyword opportunities

### Google Analytics Insights
- Traffic quality assessment and user engagement metrics
- Organic search performance analysis
- Mobile optimization recommendations
- Page performance insights and bounce rate analysis

### Technical SEO Recommendations
- Specific fixes for technical SEO issues
- Page speed optimization suggestions
- Image optimization and accessibility improvements
- Internal linking and content structure recommendations

### 30-Day Action Plan
- Prioritized roadmap for SEO improvements
- Week-by-week task breakdown with owners and deadlines
- Expected outcomes and success metrics
- Implementation guidance and best practices

## 🎨 Professional PDF Reports

The PDF reports include:
- **SEO Score Gauge**: Visual representation of overall performance
- **Performance Summary Table**: Key metrics at a glance
- **Keyword Performance Charts**: Visual analysis of extracted keywords
- **Priority Action Items**: Ranked recommendations table
- **Professional Styling**: Clean, branded design with charts and graphs

## 🔧 Configuration Options

Edit `seo_config.py` to customize:

- **Analysis Parameters**: Keyword limits, analysis periods, scoring weights
- **LLM Settings**: Model selection, temperature, token limits
- **Output Formats**: Report templates and visualization styles
- **API Configurations**: Groq, Google Analytics, and Google Sheets settings

## 🚨 Troubleshooting

### Common Issues

1. **Missing Groq API Key**: Ensure `GROQ_API_KEY` is set in `.env`
2. **Google Analytics Permissions**: Verify service account has Analytics access
3. **Network Errors**: Check internet connection and target URL accessibility
4. **Permission Errors**: Ensure write permissions for `data/` and `reports/` directories
5. **PDF Generation Issues**: Verify all dependencies are installed correctly

### Debug Mode

Add debug logging by setting environment variable:
```bash
export DEBUG=1
python main.py https://your-website.com
```

## 📋 Requirements

- **Python 3.8+**
- **Groq API key** for AI insights (free tier available)
- **Google Analytics 4** (optional, for real traffic data)
- **Google Cloud Service Account** (optional, for GA and Sheets integration)
- **Internet connection** for data collection and AI analysis

## 🔄 API Integration Status

| Feature | Status | Fallback Available |
|---------|--------|-------------------|
| **Groq AI Insights** | ✅ Active | ✅ Intelligent fallback |
| **Google Analytics** | ✅ Integrated | ✅ Realistic simulation |
| **Google Sheets** | ✅ Integrated | ✅ Local JSON storage |
| **Keyword Extraction** | ✅ Real-time | ✅ Always works |
| **PDF Generation** | ✅ Professional | ✅ Always works |

## 🚀 Advanced Usage

### Batch Analysis
```bash
# Analyze multiple websites
python main.py https://site1.com
python main.py https://site2.com
python main.py https://site3.com
```

### Custom Configuration
```python
# Modify seo_config.py for custom settings
ANALYTICS_DAYS_BACK = 90  # Analyze last 90 days
GROQ_MODEL = "llama-3.1-70b-versatile"  # Use different model
MAX_TOKENS = 2000  # Longer AI responses
```

### Automated Scheduling
```bash
# Add to crontab for daily analysis
0 9 * * * cd /path/to/seo-agent && python main.py https://your-site.com
```

## 🔮 Future Enhancements

- **Real-time Monitoring**: Continuous SEO health monitoring
- **Competitor Analysis**: Multi-site comparison and benchmarking
- **API Integrations**: Ahrefs, SEMrush, Moz API connections
- **Web Dashboard**: Interactive web interface for report viewing
- **Email Alerts**: Automated notifications for SEO changes
- **Multi-language Support**: International SEO analysis

## 📄 License

This project is for educational and demonstration purposes. Ensure compliance with website terms of service when analyzing external sites.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For questions, issues, or feature requests:
- Create an issue on GitHub
- Check the troubleshooting section
- Review the configuration options

---

**Built with ❤️ using Python, Groq AI, and modern SEO best practices**

*Last updated: January 30, 2026*