# Example: How to Add Real API Keys
# 
# This file shows you exactly how to add your real API keys to api_keys.py
# 
# STEP 1: Get your API keys from these websites:
# - Alpha Vantage: https://www.alphavantage.co/support/#api-key
# - Quandl: https://www.quandl.com/account/api  
# - FRED: https://fred.stlouisfed.org/docs/api/api_key.html
# - IEX Cloud: https://iexcloud.io/
# - Polygon.io: https://polygon.io/
# - News API: https://newsapi.org/
#
# STEP 2: Edit api_keys.py and replace the placeholder values:
#
# BEFORE (in api_keys.py):
# API_KEYS = {
#     'alpha_vantage': 'YOUR_ALPHA_VANTAGE_API_KEY_HERE',
#     'quandl': 'YOUR_QUANDL_API_KEY_HERE',
#     'fred': 'YOUR_FRED_API_KEY_HERE',
#     # ... etc
# }
# HAS_REAL_API_KEYS = False
#
# AFTER (in api_keys.py):
# API_KEYS = {
#     'alpha_vantage': 'ABC123XYZ789',  # Your real Alpha Vantage key
#     'quandl': 'DEF456GHI012',        # Your real Quandl key  
#     'fred': 'JKL345MNO678',         # Your real FRED key
#     # ... etc
# }
# HAS_REAL_API_KEYS = True
#
# STEP 3: Save the file and restart the application
#
# That's it! Your API keys are now hardcoded and ready to use.

# Example with fake but realistic-looking keys:
EXAMPLE_REAL_KEYS = {
    'alpha_vantage': 'ABC123XYZ789DEF456',
    'quandl': 'GHI789JKL012MNO345',
    'fred': 'PQR678STU901VWX234',
    'iex_cloud': 'YZA567BCD890EFG123',
    'polygon': 'HIJ456KLM789NOP012',
    'news_api': 'QRS345TUV678WXY901',
    'twitter': {
        'api_key': 'ZAB234CDE567FGH890',
        'api_secret': 'IJK123LMN456OPQ789',
        'access_token': 'RST012UVW345XYZ678',
        'access_token_secret': 'ABC901DEF234GHI567'
    }
}

print("🔑 Example API Key Configuration")
print("=" * 50)
print("This shows how your api_keys.py should look with real keys:")
print()
print("API_KEYS = {")
for service, key in EXAMPLE_REAL_KEYS.items():
    if isinstance(key, dict):
        print(f"    '{service}': {{")
        for sub_key, sub_value in key.items():
            print(f"        '{sub_key}': '{sub_value}',")
        print("    },")
    else:
        print(f"    '{service}': '{key}',")
print("}")
print()
print("HAS_REAL_API_KEYS = True")
print()
print("⚠️  Remember:")
print("1. Never share your real API keys")
print("2. Don't commit api_keys.py to version control")
print("3. Rotate your keys regularly")
print("4. Use environment variables in production")
