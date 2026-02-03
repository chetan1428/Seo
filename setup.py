#!/usr/bin/env python3
"""
Setup script for AI-Powered SEO Automation Workflow
"""

import os
import sys
from pathlib import Path

def create_directories():
    """Create necessary directories"""
    directories = ['data', 'reports']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def check_environment():
    """Check if environment is properly configured"""
    print("🔍 Checking environment configuration...")
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  .env file not found. Please copy .env.example to .env and configure your API keys.")
        return False
    
    # Check if Google API key is set
    from dotenv import load_dotenv
    load_dotenv()
    
    if not os.getenv('GOOGLE_API_KEY'):
        print("⚠️  GOOGLE_API_KEY not found in .env file. Please add your Gemini API key.")
        return False
    
    print("✅ Environment configuration looks good!")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        import subprocess
        result = subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully!")
            return True
        else:
            print(f"❌ Error installing dependencies: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error installing dependencies: {str(e)}")
        return False

def run_test():
    """Run a quick test to verify everything works"""
    print("🧪 Running system test...")
    
    try:
        from seo_config import Config
        from seo_data_collector import SEODataCollector
        from seo_analyzer import SEOAnalyzer
        from ai_insights_generator import AIInsightsGenerator
        
        # Test configuration
        config = Config()
        print("✅ Configuration loaded")
        
        # Test data collector
        collector = SEODataCollector()
        print("✅ Data collector initialized")
        
        # Test analyzer
        analyzer = SEOAnalyzer()
        print("✅ Analyzer initialized")
        
        # Test AI generator (this will check API key)
        ai_generator = AIInsightsGenerator()
        print("✅ AI insights generator initialized")
        
        print("🎉 All systems ready!")
        return True
        
    except Exception as e:
        print(f"❌ System test failed: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("=" * 60)
    print("🚀 AI-Powered SEO Automation Setup")
    print("=" * 60)
    
    # Create directories
    create_directories()
    print()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed during dependency installation")
        sys.exit(1)
    print()
    
    # Check environment
    if not check_environment():
        print("❌ Setup incomplete. Please configure your environment variables.")
        print("📝 Instructions:")
        print("   1. Copy .env.example to .env")
        print("   2. Get your Gemini API key from: https://makersuite.google.com/app/apikey")
        print("   3. Add the API key to your .env file")
        print("   4. Run this setup script again")
        sys.exit(1)
    print()
    
    # Run system test
    if not run_test():
        print("❌ Setup failed during system test")
        sys.exit(1)
    
    print()
    print("=" * 60)
    print("✅ Setup completed successfully!")
    print("=" * 60)
    print()
    print("🎯 Next steps:")
    print("   • Run the workflow: python main.py")
    print("   • Analyze a specific site: python main.py https://your-website.com")
    print("   • Check the README.md for detailed usage instructions")
    print()

if __name__ == "__main__":
    main()