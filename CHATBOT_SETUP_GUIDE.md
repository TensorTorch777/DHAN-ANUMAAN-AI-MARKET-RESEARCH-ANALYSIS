# 🤖 AI Chatbot Setup Guide

## Google Gemini API Key Setup

### Step 1: Get Your Free Gemini API Key

1. **Visit Google AI Studio**: Go to [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

2. **Sign in with Google**: Use your Google account to sign in

3. **Create API Key**: 
   - Click "Create API Key"
   - Choose "Create API key in new project" or select existing project
   - Copy the generated API key

4. **Free Tier Limits**:
   - **15 requests per minute**
   - **1 million tokens per day**
   - **Perfect for personal use!**

### Step 2: Add API Key to Your Project

1. **Open `api_keys.py`** in your project directory

2. **Find the Gemini section**:
   ```python
   # Google Gemini API (for AI chatbot) - Get free key from: https://makersuite.google.com/app/apikey
   'gemini': 'YOUR_GEMINI_API_KEY_HERE',
   ```

3. **Replace with your actual key**:
   ```python
   'gemini': 'AIzaSyC...your_actual_key_here',
   ```

4. **Save the file**

### Step 3: Install Required Packages

Run the installation script:
```bash
python install_chatbot.py
```

Or install manually:
```bash
pip install google-generativeai scikit-learn langchain langchain-google-genai
```

### Step 4: Test Your Setup

1. **Launch the dashboard**:
   ```bash
   python run_dashboard.py
   ```

2. **Navigate to Settings**: Check that Gemini shows "✅ API key configured"

3. **Go to AI Chatbot page**: Test the chatbot functionality

## 🤖 Chatbot Features

### What the AI Chatbot Can Do:

- **📊 Stock Analysis**: "Analyze Apple stock"
- **📈 Market Trends**: "What's the current market trend?"
- **🔍 Technical Indicators**: "Explain RSI indicator"
- **💡 Investment Advice**: "Should I buy Tesla?"
- **⚠️ Risk Assessment**: "What are the risks of crypto investing?"

### Example Conversations:

**User**: "Analyze AAPL stock"
**AI**: Provides current price, RSI, MACD, volatility, and investment recommendation

**User**: "What's the market trend for tech stocks?"
**AI**: Analyzes tech sector performance, key trends, and outlook

**User**: "Explain RSI indicator"
**AI**: Detailed explanation of RSI, how to interpret it, and trading signals

## 🔧 Troubleshooting

### Common Issues:

1. **"Demo Mode" Warning**:
   - Check that your API key is correctly added to `api_keys.py`
   - Ensure `HAS_REAL_API_KEYS = True`

2. **Import Errors**:
   - Run `pip install google-generativeai`
   - Check Python version compatibility

3. **API Rate Limits**:
   - Free tier: 15 requests/minute
   - Wait a minute if you hit the limit

4. **Network Issues**:
   - Check internet connection
   - Verify API key is valid

### Getting Help:

- **Google AI Studio**: [https://makersuite.google.com/](https://makersuite.google.com/)
- **Gemini API Docs**: [https://ai.google.dev/docs](https://ai.google.dev/docs)
- **Project Issues**: Check the project README.md

## 🎯 Pro Tips

1. **Be Specific**: Ask detailed questions for better responses
2. **Use Stock Symbols**: Mention ticker symbols (AAPL, MSFT, etc.)
3. **Ask Follow-ups**: The chatbot remembers conversation context
4. **Combine Analysis**: Ask for both technical and fundamental analysis

## 🔒 Security Notes

- **Never share your API key**
- **Don't commit api_keys.py to git**
- **Rotate keys regularly**
- **Monitor usage in Google AI Studio**

## 🚀 Advanced Usage

### Custom Prompts:
The chatbot can handle complex queries like:
- "Compare AAPL and MSFT performance over the last 6 months"
- "What are the key risks for investing in cryptocurrency?"
- "Explain the relationship between interest rates and stock prices"

### Integration:
The chatbot integrates with your existing market data sources:
- Real-time stock prices
- Technical indicators (RSI, MACD)
- Market sentiment analysis
- Economic indicators

---

**🎉 Enjoy your AI-powered market analysis chatbot!**
