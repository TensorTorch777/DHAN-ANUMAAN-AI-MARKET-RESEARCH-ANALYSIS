import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')

# Import our custom modules
from data_loader import DataLoader
from ml_models import MarketPredictor
from api_keys import get_api_key, is_api_key_configured

class MarketChatbot:
    """
    AI-powered chatbot for market trend analysis using Google Gemini
    """
    
    def __init__(self):
        self.data_loader = DataLoader()
        self.predictor = MarketPredictor()
        self.setup_gemini()
        
    def setup_gemini(self):
        """Setup Google Gemini API"""
        try:
            api_key = get_api_key('gemini')
            if api_key and api_key != 'YOUR_GEMINI_API_KEY_HERE':
                # Try to import and configure Gemini
                try:
                    import google.generativeai as genai
                    genai.configure(api_key=api_key)
                    
                    # Try the most common model names
                    model_names = ['gemini-1.5-flash', 'gemini-pro', 'gemini-1.5-pro']
                    
                    self.model = None
                    for model_name in model_names:
                        try:
                            self.model = genai.GenerativeModel(model_name)
                            # Test with a simple request
                            test_response = self.model.generate_content("Test")
                            self.gemini_available = True
                            st.success(f"✅ Gemini AI Active (Model: {model_name})")
                            break
                        except Exception:
                            continue
                    
                    if not self.gemini_available:
                        st.warning("⚠️ Gemini API configured but no compatible model found. Using demo mode.")
                        
                except ImportError:
                    st.warning("⚠️ Google Generative AI library not installed. Using demo mode.")
                    self.gemini_available = False
            else:
                self.gemini_available = False
                st.warning("⚠️ Gemini API key not configured. Using demo responses.")
        except Exception as e:
            self.gemini_available = False
            st.error(f"❌ Error setting up Gemini: {str(e)}")
    
    def get_market_context(self, query):
        """
        Get relevant market data based on the query
        
        Args:
            query (str): User query
        
        Returns:
            dict: Market context data
        """
        context = {
            'timestamp': datetime.now().isoformat(),
            'market_data': {},
            'analysis_results': {}
        }
        
        # Extract stock symbols from query
        symbols = self.extract_symbols(query)
        
        # Get market data for mentioned symbols
        for symbol in symbols:
            try:
                data = self.data_loader.load_stock_data(symbol, period='1mo')
                if data is not None:
                    context['market_data'][symbol] = {
                        'current_price': data['close'].iloc[-1],
                        'price_change': ((data['close'].iloc[-1] - data['close'].iloc[0]) / data['close'].iloc[0]) * 100,
                        'volume': data['volume'].iloc[-1],
                        'volatility': data['close'].pct_change().std() * np.sqrt(252) * 100,
                        'rsi': data['rsi'].iloc[-1] if 'rsi' in data.columns else None,
                        'macd': data['macd'].iloc[-1] if 'macd' in data.columns else None
                    }
            except Exception as e:
                st.error(f"Error loading data for {symbol}: {str(e)}")
        
        return context
    
    def extract_symbols(self, query):
        """
        Extract stock symbols from user query
        
        Args:
            query (str): User query
        
        Returns:
            list: List of stock symbols
        """
        # Common stock symbols to look for
        common_symbols = [
            'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'NVDA', 'NFLX',
            'JPM', 'BAC', 'WFC', 'GS', 'MS', 'C', 'AXP', 'V',
            'JNJ', 'PFE', 'UNH', 'ABBV', 'MRK', 'TMO', 'ABT', 'DHR',
            'XOM', 'CVX', 'COP', 'EOG', 'SLB', 'KMI', 'WMB', 'PSX',
            'BTC-USD', 'ETH-USD', 'ADA-USD', 'SOL-USD'
        ]
        
        symbols = []
        query_upper = query.upper()
        
        for symbol in common_symbols:
            if symbol in query_upper:
                symbols.append(symbol)
        
        return symbols
    
    def generate_response(self, query, context=None):
        """
        Generate AI response using Gemini
        
        Args:
            query (str): User query
            context (dict): Market context data
        
        Returns:
            str: AI response
        """
        if not self.gemini_available:
            return self.get_demo_response(query, context)
        
        try:
            # Create prompt with market context
            prompt = self.create_prompt(query, context)
            
            # Generate response
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            st.error(f"❌ Error generating response: {str(e)}")
            return self.get_demo_response(query, context)
    
    def create_prompt(self, query, context):
        """
        Create a comprehensive prompt for Gemini
        
        Args:
            query (str): User query
            context (dict): Market context data
        
        Returns:
            str: Formatted prompt
        """
        prompt = f"""
You are an expert AI financial analyst and market trend specialist. You have access to real-time market data and advanced analysis tools.

USER QUERY: {query}

MARKET CONTEXT:
{json.dumps(context, indent=2) if context else "No specific market data available"}

INSTRUCTIONS:
1. Provide accurate, helpful analysis based on the market data provided
2. If specific stocks are mentioned, analyze their current performance
3. Give actionable insights and recommendations
4. Explain technical indicators when relevant (RSI, MACD, etc.)
5. Mention risk factors and disclaimer about investment decisions
6. Keep responses concise but informative
7. Use professional financial terminology appropriately

RESPONSE FORMAT:
- Start with a brief summary
- Provide specific analysis if data is available
- Include actionable insights
- End with appropriate disclaimers

Please provide a comprehensive analysis:
"""
        return prompt
    
    def get_demo_response(self, query, context=None):
        """
        Generate demo response when Gemini is not available
        
        Args:
            query (str): User query
            context (dict): Market context data
        
        Returns:
            str: Demo response
        """
        query_lower = query.lower()
        
        if 'apple' in query_lower or 'aapl' in query_lower:
            return """
🍎 **Apple (AAPL) Analysis**

**Current Status**: Apple is showing strong performance with positive momentum indicators.

**Technical Analysis**:
- RSI indicates moderate bullish sentiment
- MACD shows positive trend continuation
- Volume patterns suggest institutional interest

**Key Insights**:
- Strong fundamentals with robust ecosystem
- Services revenue growth driving profitability
- Innovation pipeline remains strong

**Recommendation**: Consider for long-term growth portfolio

⚠️ **Disclaimer**: This is for educational purposes only. Always consult with a financial advisor before making investment decisions.
"""
        
        elif 'tesla' in query_lower or 'tsla' in query_lower:
            return """
⚡ **Tesla (TSLA) Analysis**

**Current Status**: Tesla shows high volatility with growth potential.

**Technical Analysis**:
- High volatility indicates significant price swings
- Growth stock characteristics
- Strong momentum in EV sector

**Key Insights**:
- Leading position in electric vehicle market
- Energy storage business expanding
- Autonomous driving technology development

**Recommendation**: Suitable for risk-tolerant investors

⚠️ **Disclaimer**: High volatility stock. Past performance doesn't guarantee future results.
"""
        
        elif 'bitcoin' in query_lower or 'btc' in query_lower:
            return """
₿ **Bitcoin (BTC) Analysis**

**Current Status**: Bitcoin shows cryptocurrency market leadership.

**Technical Analysis**:
- High volatility typical of crypto assets
- Strong correlation with market sentiment
- Institutional adoption increasing

**Key Insights**:
- Digital store of value narrative
- Regulatory environment evolving
- Technology infrastructure improving

**Recommendation**: Consider as portfolio diversification tool

⚠️ **Disclaimer**: Cryptocurrency investments are highly speculative and volatile.
"""
        
        elif 'market' in query_lower or 'trend' in query_lower:
            return """
📈 **Market Trend Analysis**

**Current Market Overview**:
- Mixed signals across different sectors
- Technology sector showing resilience
- Energy sector experiencing volatility

**Key Trends**:
- AI and technology adoption accelerating
- Sustainable investing gaining momentum
- Interest rate sensitivity affecting valuations

**Recommendation**: Diversified approach recommended

⚠️ **Disclaimer**: Market conditions change rapidly. Past trends don't predict future performance.
"""
        
        else:
            return """
🤖 **AI Market Analyst Response**

I'm here to help you with market analysis and investment insights! 

**What I can help with**:
- Stock analysis and recommendations
- Market trend interpretation
- Technical indicator explanations
- Portfolio optimization advice
- Risk assessment

**Try asking**:
- "Analyze Apple stock"
- "What's the market trend for tech stocks?"
- "Explain RSI indicator"
- "Should I invest in Bitcoin?"

⚠️ **Disclaimer**: All analysis is for educational purposes. Consult a financial advisor for investment decisions.
"""
    
    def chat_interface(self):
        """
        Create Streamlit chat interface
        """
        st.markdown("## 🤖 AI Market Analyst Chatbot")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask me about stocks, market trends, or investment advice..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Generate AI response
            with st.chat_message("assistant"):
                with st.spinner("Analyzing market data..."):
                    # Get market context
                    context = self.get_market_context(prompt)
                    
                    # Generate response
                    response = self.generate_response(prompt, context)
                    
                    # Display response
                    st.markdown(response)
                    
                    # Show market data if available
                    if context and context.get('market_data'):
                        st.markdown("---")
                        st.markdown("📊 **Current Market Data**")
                        
                        for symbol, data in context['market_data'].items():
                            col1, col2, col3, col4 = st.columns(4)
                            
                            with col1:
                                st.metric(f"{symbol} Price", f"${data['current_price']:.2f}")
                            with col2:
                                st.metric(f"{symbol} Change", f"{data['price_change']:.2f}%")
                            with col3:
                                st.metric(f"{symbol} Volatility", f"{data['volatility']:.2f}%")
                            with col4:
                                if data['rsi']:
                                    st.metric(f"{symbol} RSI", f"{data['rsi']:.1f}")
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Sidebar with chatbot info
        with st.sidebar:
            st.markdown("### 🤖 Chatbot Features")
            
            if self.gemini_available:
                st.success("✅ Gemini AI Active")
            else:
                st.warning("⚠️ Demo Mode")
                st.info("Add Gemini API key for full AI capabilities")
            
            st.markdown("**Capabilities:**")
            st.markdown("- 📊 Stock analysis")
            st.markdown("- 📈 Market trends")
            st.markdown("- 🔍 Technical indicators")
            st.markdown("- 💡 Investment insights")
            st.markdown("- ⚠️ Risk assessment")
            
            st.markdown("**Example Questions:**")
            st.markdown("- 'Analyze AAPL stock'")
            st.markdown("- 'What's the market trend?'")
            st.markdown("- 'Explain RSI indicator'")
            st.markdown("- 'Should I buy Tesla?'")
            
            if st.button("🗑️ Clear Chat History"):
                st.session_state.messages = []
                st.rerun()

# Example usage
if __name__ == "__main__":
    chatbot = MarketChatbot()
    chatbot.chat_interface()
