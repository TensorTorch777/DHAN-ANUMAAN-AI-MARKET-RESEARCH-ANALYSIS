#!/usr/bin/env python3
"""
Check available Gemini models with proper error handling
"""

import google.generativeai as genai
from api_keys import get_api_key

def check_gemini_models():
    """Check what Gemini models are available"""
    
    print("🔍 Checking available Gemini models...")
    
    try:
        api_key = get_api_key('gemini')
        if not api_key or api_key == 'YOUR_GEMINI_API_KEY_HERE':
            print("❌ No Gemini API key configured")
            return
        
        genai.configure(api_key=api_key)
        
        # List all available models
        models = genai.list_models()
        
        print("\n📋 Available models:")
        available_models = []
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                model_name = model.name.split('/')[-1]  # Get just the model name
                available_models.append(model_name)
                print(f"  ✅ {model_name}")
            else:
                print(f"  ❌ {model.name} (no generateContent)")
        
        # Try to use the first available model
        if available_models:
            for model_name in available_models:
                try:
                    test_model = genai.GenerativeModel(model_name)
                    response = test_model.generate_content("Hello, test message")
                    print(f"\n✅ Successfully tested {model_name}: {response.text[:50]}...")
                    return model_name
                except Exception as e:
                    print(f"❌ Failed to test {model_name}: {str(e)}")
                    continue
        
        print("\n❌ No working models found")
        
    except Exception as e:
        print(f"❌ Error checking models: {str(e)}")

if __name__ == "__main__":
    check_gemini_models()
