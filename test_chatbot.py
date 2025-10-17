#!/usr/bin/env python3
"""
Test script for the AI Market Chatbot
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_chatbot():
    """Test the chatbot functionality"""
    
    print("🤖 Testing AI Market Chatbot")
    print("=" * 40)
    
    try:
        # Test imports
        print("📦 Testing imports...")
        from chatbot import MarketChatbot
        print("✅ MarketChatbot imported successfully")
        
        # Test API key configuration
        print("\n🔑 Testing API key configuration...")
        from api_keys import get_api_key, is_api_key_configured
        
        gemini_key = get_api_key('gemini')
        openai_key = get_api_key('openai')
        
        print(f"Gemini API Key: {'✅ Configured' if gemini_key and gemini_key != 'YOUR_GEMINI_API_KEY_HERE' else '❌ Not configured'}")
        print(f"OpenAI API Key: {'✅ Configured' if openai_key and openai_key != 'YOUR_OPENAI_API_KEY_HERE' else '❌ Not configured'}")
        
        # Test chatbot initialization
        print("\n🤖 Testing chatbot initialization...")
        chatbot = MarketChatbot()
        
        if chatbot.gemini_available:
            print("✅ Gemini AI is available")
        else:
            print("⚠️ Gemini AI not available - will use demo mode")
        
        # Test demo response
        print("\n💬 Testing demo response...")
        demo_response = chatbot.get_demo_response("Analyze Apple stock")
        print("✅ Demo response generated successfully")
        print(f"Response preview: {demo_response[:100]}...")
        
        print("\n🎉 All tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return False

def test_gemini_api():
    """Test Gemini API directly"""
    
    print("\n🔬 Testing Gemini API directly...")
    
    try:
        import google.generativeai as genai
        from api_keys import get_api_key
        
        api_key = get_api_key('gemini')
        if not api_key or api_key == 'YOUR_GEMINI_API_KEY_HERE':
            print("❌ No Gemini API key configured")
            return False
        
        genai.configure(api_key=api_key)
        
        # List available models
        print("📋 Available models:")
        models = genai.list_models()
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"  - {model.name}")
        
        # Test with a simple model
        model = genai.GenerativeModel('gemini-1.5-flash-002')
        response = model.generate_content("Hello, test message")
        print(f"✅ API test successful: {response.text[:50]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Gemini API test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 AI Market Chatbot Test Suite")
    print("=" * 50)
    
    # Test chatbot
    chatbot_success = test_chatbot()
    
    # Test Gemini API
    gemini_success = test_gemini_api()
    
    print("\n📊 Test Results:")
    print(f"Chatbot Tests: {'✅ PASSED' if chatbot_success else '❌ FAILED'}")
    print(f"Gemini API Tests: {'✅ PASSED' if gemini_success else '❌ FAILED'}")
    
    if chatbot_success and gemini_success:
        print("\n🎉 All tests passed! Your chatbot is ready to use.")
        print("\n📝 Next steps:")
        print("1. Run: python run_dashboard.py")
        print("2. Navigate to '🤖 AI Chatbot' page")
        print("3. Start chatting!")
    else:
        print("\n⚠️ Some tests failed. Check the errors above.")
    
    sys.exit(0 if (chatbot_success and gemini_success) else 1)
