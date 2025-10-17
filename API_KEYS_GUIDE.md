# 🔑 API Keys Management Guide

## Overview
This guide explains how to hardcode API keys for the AI Market Trend Analysis project.

## 📁 Files Created

### 1. `api_keys.py` - Main API Keys File
- Contains all API key configurations
- Includes demo keys for testing
- Automatically switches between demo and real keys

### 2. `api_keys_example.py` - Example Configuration
- Shows exactly how to format real API keys
- Provides realistic examples

### 3. `.gitignore` - Security Protection
- Prevents API keys from being committed to version control
- Protects sensitive information

## 🚀 Quick Setup

### Step 1: Get Free API Keys
Visit these websites to get free API keys:

| Service | Website | Free Tier Limits |
|---------|---------|------------------|
| **Alpha Vantage** | https://www.alphavantage.co/support/#api-key | 5 requests/minute |
| **Quandl** | https://www.quandl.com/account/api | 50 requests/day |
| **FRED** | https://fred.stlouisfed.org/docs/api/api_key.html | 120 requests/minute |
| **IEX Cloud** | https://iexcloud.io/ | 500 requests/month |
| **Polygon.io** | https://polygon.io/ | 5 requests/minute |
| **News API** | https://newsapi.org/ | 100 requests/day |

### Step 2: Edit `api_keys.py`
Replace the placeholder values with your real API keys:

```python
# BEFORE
API_KEYS = {
    'alpha_vantage': 'YOUR_ALPHA_VANTAGE_API_KEY_HERE',
    'quandl': 'YOUR_QUANDL_API_KEY_HERE',
    # ... etc
}
HAS_REAL_API_KEYS = False

# AFTER
API_KEYS = {
    'alpha_vantage': 'ABC123XYZ789DEF456',  # Your real key
    'quandl': 'GHI789JKL012MNO345',        # Your real key
    # ... etc
}
HAS_REAL_API_KEYS = True
```

### Step 3: Restart Application
```bash
# Stop the current application (Ctrl+C)
# Then restart
python run_dashboard.py
```

## 🔧 How It Works

### Automatic Key Detection
The system automatically detects if you have real API keys:

```python
# In config.py
DATA_SOURCES = {
    'alpha_vantage': {
        'enabled': is_api_key_configured('alpha_vantage'),
        'api_key': get_api_key('alpha_vantage'),
        # ... other settings
    }
}
```

### Demo vs Real Keys
- **Demo Keys**: Used when `HAS_REAL_API_KEYS = False`
- **Real Keys**: Used when `HAS_REAL_API_KEYS = True`

### Status Checking
```python
# Check if a service is configured
from api_keys import is_api_key_configured
if is_api_key_configured('alpha_vantage'):
    print("Alpha Vantage is configured!")
```

## 🌐 Streamlit Dashboard Integration

The Streamlit dashboard automatically shows API key status:

- ✅ **Green**: API key configured
- ⚠️ **Yellow**: No API key (using demo)
- 🔍 **View Key**: Button to see partial key

## 🔒 Security Best Practices

### 1. Never Commit API Keys
- `api_keys.py` is in `.gitignore`
- Never share your real API keys
- Use environment variables in production

### 2. Key Rotation
- Rotate API keys regularly
- Monitor API usage
- Set up usage alerts

### 3. Access Control
- Limit API key permissions
- Use different keys for different environments
- Monitor for unauthorized usage

## 🧪 Testing

### Test API Key Configuration
```bash
python api_keys.py
```

### Test Data Source Status
```bash
python -c "from config import DATA_SOURCES; print([f'{k}: {\"Enabled\" if v[\"enabled\"] else \"Disabled\"}' for k, v in DATA_SOURCES.items()])"
```

### Test Streamlit Integration
```bash
python run_dashboard.py
# Go to Settings page to see API key status
```

## 📊 Data Source Capabilities

### With API Keys Enabled:
- **Alpha Vantage**: Real-time data, technical indicators, fundamental data
- **Quandl**: Economic indicators, alternative data
- **FRED**: Federal Reserve economic data
- **IEX Cloud**: Real-time market data
- **Polygon.io**: Real-time data, options, forex
- **News API**: Financial news for sentiment analysis

### Without API Keys:
- **Yahoo Finance**: Stock prices, crypto, basic data (always available)
- **Demo Mode**: Limited functionality with placeholder data

## 🚨 Troubleshooting

### Common Issues:

1. **"api_keys.py not found"**
   - Make sure `api_keys.py` exists in the project root
   - Check file permissions

2. **"API key not working"**
   - Verify the key is correct
   - Check if the service is enabled
   - Ensure you haven't exceeded rate limits

3. **"Still using demo keys"**
   - Set `HAS_REAL_API_KEYS = True`
   - Restart the application

### Debug Commands:
```bash
# Check API key status
python api_keys.py

# Test specific service
python -c "from api_keys import is_api_key_configured; print(is_api_key_configured('alpha_vantage'))"

# View configuration
python -c "from config import DATA_SOURCES; print(DATA_SOURCES)"
```

## 🎯 Next Steps

1. **Get API Keys**: Sign up for free accounts
2. **Configure Keys**: Edit `api_keys.py`
3. **Test Integration**: Run the dashboard
4. **Monitor Usage**: Check API usage regularly
5. **Scale Up**: Consider paid plans for higher limits

## 📞 Support

If you need help with API key configuration:
1. Check the example files
2. Review the error messages
3. Test with demo keys first
4. Contact the development team

---

**⚠️ Remember**: API keys are sensitive information. Keep them secure and never share them publicly!
