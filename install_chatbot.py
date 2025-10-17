#!/usr/bin/env python3
"""
Installation script for AI Market Trend Analysis with Chatbot
"""

import subprocess
import sys
import os

def install_packages():
    """Install required packages for the chatbot"""
    
    packages = [
        "google-generativeai>=0.3.0",
        "scikit-learn>=1.3.0",
        "langchain>=0.1.0",
        "langchain-google-genai>=0.0.5"
    ]
    
    print("🤖 Installing AI Chatbot packages...")
    print("=" * 50)
    
    for package in packages:
        try:
            print(f"📦 Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error installing {package}: {e}")
            return False
    
    print("\n🎉 All packages installed successfully!")
    return True

def test_imports():
    """Test if all required modules can be imported"""
    
    print("\n🧪 Testing imports...")
    
    try:
        import google.generativeai as genai
        print("✅ Google Generative AI imported successfully")
    except ImportError as e:
        print(f"❌ Error importing Google Generative AI: {e}")
        return False
    
    try:
        import sklearn
        print("✅ Scikit-learn imported successfully")
    except ImportError as e:
        print(f"❌ Error importing scikit-learn: {e}")
        return False
    
    try:
        from chatbot import MarketChatbot
        print("✅ MarketChatbot imported successfully")
    except ImportError as e:
        print(f"❌ Error importing MarketChatbot: {e}")
        return False
    
    print("\n🎉 All imports successful!")
    return True

def main():
    """Main installation function"""
    
    print("🚀 AI Market Trend Analysis - Chatbot Installation")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("chatbot.py"):
        print("❌ Please run this script from the project root directory")
        return False
    
    # Install packages
    if not install_packages():
        print("❌ Package installation failed")
        return False
    
    # Test imports
    if not test_imports():
        print("❌ Import tests failed")
        return False
    
    print("\n🎉 Installation completed successfully!")
    print("\n📝 Next steps:")
    print("1. Get a free Gemini API key from: https://makersuite.google.com/app/apikey")
    print("2. Add it to api_keys.py")
    print("3. Run: python run_dashboard.py")
    print("4. Navigate to '🤖 AI Chatbot' page")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
