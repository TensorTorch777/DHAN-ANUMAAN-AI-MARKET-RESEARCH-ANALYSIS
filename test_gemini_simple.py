#!/usr/bin/env python3
"""
Simple Gemini API test
"""

import google.generativeai as genai
from api_keys import get_api_key

def test_gemini_simple():
    """Simple test of Gemini API"""
    
    try:
        api_key = get_api_key('gemini')
        if not api_key or api_key == 'YOUR_GEMINI_API_KEY_HERE':
            print("❌ No Gemini API key configured")
            return False
        
        genai.configure(api_key=api_key)
        
        # Try the current supported model names
        model_names = [
            'gemini-2.0-flash-exp',
            'gemini-1.5-flash-002',
            'gemini-1.5-pro-002',
            'gemini-1.5-flash',
            'gemini-1.5-pro'
        ]
        
        for model_name in model_names:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content("Hello, this is a test message.")
                print(f"✅ Gemini API working with {model_name}! Response: {response.text}")
                return True
            except Exception as e:
                print(f"❌ Model {model_name} failed: {str(e)}")
                continue
        
        print("❌ All models failed")
        return False
        
    except Exception as e:
        print(f"❌ Gemini API failed: {str(e)}")
        return False

if __name__ == "__main__":
    test_gemini_simple()
