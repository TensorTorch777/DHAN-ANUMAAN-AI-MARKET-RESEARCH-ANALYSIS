#!/usr/bin/env python3
"""
Test script for OpenAI-powered AI Market Chatbot
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_openai_chatbot():
    """Test the OpenAI chatbot functionality"""
    
    print("🤖 Testing OpenAI AI Market Chatbot")
    print("=" * 45)
    
    try:
        # Test imports
        print("📦 Testing imports...")
        from chatbot import MarketChatbot
        print("✅ MarketChatbot imported successfully")
        
        # Test API key configuration
        print("\n🔑 Testing API key configuration...")
        from api_keys import get_api_key, is_api_key_configured
        
        openai_key = get_api_key('openai')
        print(f"OpenAI API Key: {'✅ Configured' if openai_key and openai_key != 'YOUR_OPENAI_API_KEY_HERE' else '❌ Not configured'}")
        
        # Test chatbot initialization
        print("\n🤖 Testing chatbot initialization...")
        chatbot = MarketChatbot()
        
        if chatbot.openai_available:
            print("✅ OpenAI AI is available")
        else:
            print("⚠️ OpenAI AI not available - will use demo mode")
        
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

def test_openai_api():
    """Test OpenAI API directly"""
    
    print("\n🔬 Testing OpenAI API directly...")
    
    try:
        from openai import OpenAI
        from api_keys import get_api_key
        
        api_key = get_api_key('openai')
        if not api_key or api_key == 'YOUR_OPENAI_API_KEY_HERE':
            print("❌ No OpenAI API key configured")
            return False
        
        # Configure client for OpenRouter or OpenAI
        if api_key.startswith('sk-or-v1-'):
            # OpenRouter API key
            client = OpenAI(
                api_key=api_key,
                base_url="https://openrouter.ai/api/v1"
            )
        else:
            # Standard OpenAI API key
            client = OpenAI(api_key=api_key)
        
        # Test with a simple request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello, test message"}],
            max_tokens=50
        )
        
        print(f"✅ API test successful: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 OpenAI AI Market Chatbot Test Suite")
    print("=" * 50)
    
    # Test chatbot
    chatbot_success = test_openai_chatbot()
    
    # Test OpenAI API
    openai_success = test_openai_api()
    
    print("\n📊 Test Results:")
    print(f"Chatbot Tests: {'✅ PASSED' if chatbot_success else '❌ FAILED'}")
    print(f"OpenAI API Tests: {'✅ PASSED' if openai_success else '❌ FAILED'}")
    
    if chatbot_success and openai_success:
        print("\n🎉 All tests passed! Your OpenAI chatbot is ready to use.")
        print("\n📝 Next steps:")
        print("1. Run: python run_dashboard.py")
        print("2. Navigate to '🤖 AI Chatbot' page")
        print("3. Start chatting with AI!")
    else:
        print("\n⚠️ Some tests failed. Check the errors above.")
    
    sys.exit(0 if (chatbot_success and openai_success) else 1)
