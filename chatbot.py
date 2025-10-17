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

# Google Gemini API
try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

class MarketChatbot:
    """
    AI-powered chatbot for market trend analysis using Google Gemini API
    """
    
    def __init__(self):
        self.data_loader = DataLoader()
        self.predictor = MarketPredictor()
        self.setup_gemini()
        
    def setup_gemini(self):
        """Setup Google Gemini API"""
        try:
            if not GEMINI_AVAILABLE:
                st.warning("Google Generative AI library not installed. Using demo responses.")
                self.gemini_available = False
                return
                
            api_key = get_api_key('gemini')
            if api_key and api_key != 'YOUR_GEMINI_API_KEY_HERE':
                # Configure Gemini
                genai.configure(api_key=api_key)
                
                # Try the current supported model names (Gemini 1.0 models retired)
                model_names = [
                    'gemini-2.0-flash-exp',  # This one works!
                    'gemini-1.5-flash-002',
                    'gemini-1.5-pro-002',
                    'gemini-1.5-flash',
                    'gemini-1.5-pro'
                ]
                
                self.model = None
                for model_name in model_names:
                    try:
                        self.model = genai.GenerativeModel(model_name)
                        # Test the model with a simple request
                        test_response = self.model.generate_content("Hello")
                        self.gemini_available = True
                        # Removed green success bar - Gemini AI is active silently
                        break
                    except Exception as model_error:
                        continue
                
                if not self.gemini_available:
                        st.warning("Gemini API configured but no compatible model found. Using demo mode.")
            else:
                self.gemini_available = False
                st.warning("Gemini API key not configured. Using demo responses.")
        except Exception as e:
            self.gemini_available = False
            st.error(f"Error setting up Gemini: {str(e)}")
    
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
    
    def safe_json_dumps(self, obj):
        """
        Safely convert object to JSON, handling numpy/pandas types
        
        Args:
            obj: Object to convert to JSON
        
        Returns:
            str: JSON string
        """
        try:
            # Convert numpy/pandas types to Python native types
            if isinstance(obj, dict):
                safe_obj = {}
                for key, value in obj.items():
                    if hasattr(value, 'item'):  # numpy scalar
                        safe_obj[key] = value.item()
                    elif hasattr(value, 'tolist'):  # numpy array
                        safe_obj[key] = value.tolist()
                    elif isinstance(value, dict):
                        safe_obj[key] = self.safe_json_dumps(value)
                    else:
                        safe_obj[key] = value
                return json.dumps(safe_obj, indent=2)
            else:
                return json.dumps(obj, indent=2)
        except Exception:
            return str(obj)
    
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
            
            # Generate response using Gemini
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            st.error(f"Error generating response: {str(e)}")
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
        prompt = f"""You are an expert AI financial analyst and market trend specialist. You have access to real-time market data and advanced analysis tools.

USER QUERY: {query}

MARKET CONTEXT:
{self.safe_json_dumps(context) if context else "No specific market data available"}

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

Please provide a comprehensive analysis:"""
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
**Apple (AAPL) Analysis**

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

**Disclaimer**: This is for educational purposes only. Always consult with a financial advisor before making investment decisions.
"""
        
        elif 'tesla' in query_lower or 'tsla' in query_lower:
            return """
**Tesla (TSLA) Analysis**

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

**Disclaimer**: High volatility stock. Past performance doesn't guarantee future results.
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

**Disclaimer**: Cryptocurrency investments are highly speculative and volatile.
"""
        
        elif 'lg' in query_lower:
            return """
📱 **LG Stock Analysis**

**Current Status**: LG Electronics shows mixed performance with technology sector trends.

**Technical Analysis**:
- Consumer electronics market volatility
- Competition from other tech giants
- Innovation in display technology

**Key Insights**:
- Strong position in display technology
- Diversified product portfolio
- Global market presence
- Focus on premium segments

**Recommendation**: Consider for technology sector exposure

**Disclaimer**: This is for educational purposes only. Always consult with a financial advisor before making investment decisions.
"""
        
        elif 'market' in query_lower or 'trend' in query_lower:
            return """
**Market Trend Analysis**

**Current Market Overview**:
- Mixed signals across different sectors
- Technology sector showing resilience
- Energy sector experiencing volatility

**Key Trends**:
- AI and technology adoption accelerating
- Sustainable investing gaining momentum
- Interest rate sensitivity affecting valuations

**Recommendation**: Diversified approach recommended

**Disclaimer**: Market conditions change rapidly. Past trends don't predict future performance.
"""
        
        elif 'rsi' in query_lower:
            return """
**RSI (Relative Strength Index) Explained**

**What is RSI?**
RSI is a momentum oscillator that measures the speed and magnitude of price changes. It ranges from 0 to 100.

**How to Read RSI:**
- **Above 70**: Overbought (potential sell signal)
- **Below 30**: Oversold (potential buy signal)
- **50**: Neutral zone

**Trading Signals**:
- RSI > 70: Consider selling or shorting
- RSI < 30: Consider buying
- RSI divergence: Price vs RSI moving opposite directions

**Best Practices**:
- Use with other indicators
- Consider market context
- Avoid trading solely on RSI

**Disclaimer**: RSI is just one tool. Always combine with other analysis methods.
"""
        
        elif 'macd' in query_lower:
            return """
**MACD (Moving Average Convergence Divergence) Explained**

**What is MACD?**
MACD is a trend-following momentum indicator that shows the relationship between two moving averages.

**MACD Components**:
- **MACD Line**: 12-period EMA - 26-period EMA
- **Signal Line**: 9-period EMA of MACD line
- **Histogram**: MACD line - Signal line

**Trading Signals**:
- **Bullish**: MACD crosses above signal line
- **Bearish**: MACD crosses below signal line
- **Divergence**: Price vs MACD moving opposite directions

**Interpretation**:
- Positive MACD: Bullish momentum
- Negative MACD: Bearish momentum
- Increasing histogram: Strengthening trend

**Disclaimer**: MACD works best in trending markets. Use with other indicators for confirmation.
"""
        
        elif 'crypto' in query_lower or 'cryptocurrency' in query_lower:
            return """
**Cryptocurrency Market Outlook**

**Current Crypto Landscape**:
- Bitcoin remains the dominant cryptocurrency
- Altcoins showing mixed performance
- Regulatory environment evolving globally

**Key Factors**:
- Institutional adoption increasing
- DeFi (Decentralized Finance) growth
- NFT market stabilization
- Central Bank Digital Currencies (CBDCs)

**Investment Considerations**:
- High volatility and risk
- 24/7 market trading
- Regulatory uncertainty
- Technology innovation

**Portfolio Allocation**:
- Conservative: 1-5% of portfolio
- Moderate: 5-10% of portfolio
- Aggressive: 10-20% of portfolio

**Disclaimer**: Cryptocurrency investments are highly speculative and volatile. Only invest what you can afford to lose.
"""
        
        elif 'risk' in query_lower:
            return """
**Investment Risk Assessment**

**Main Types of Risk**:

**1. Market Risk**
- Overall market declines
- Economic recessions
- Interest rate changes

**2. Company-Specific Risk**
- Poor management decisions
- Industry disruption
- Financial difficulties

**3. Liquidity Risk**
- Difficulty selling assets quickly
- Market volatility
- Low trading volume

**4. Inflation Risk**
- Purchasing power erosion
- Rising costs
- Currency devaluation

**Risk Management Strategies**:
- Diversification across sectors
- Dollar-cost averaging
- Regular portfolio rebalancing
- Emergency fund maintenance

**Disclaimer**: All investments carry risk. Past performance doesn't guarantee future results.
"""
        
        elif 'tip' in query_lower or 'advice' in query_lower:
            return """
**Investment Tips & Best Practices**

**Fundamental Principles**:

**1. Start Early**
- Time in market beats timing the market
- Compound interest is powerful
- Regular contributions matter

**2. Diversify Your Portfolio**
- Spread across different sectors
- Mix of stocks, bonds, and alternatives
- Geographic diversification

**3. Invest Regularly**
- Dollar-cost averaging
- Systematic investment plans
- Avoid emotional decisions

**4. Research Before Investing**
- Understand what you're buying
- Read company financials
- Follow market trends

**5. Long-term Perspective**
- Avoid day trading
- Focus on fundamentals
- Patience pays off

**Disclaimer**: These are general guidelines. Consult a financial advisor for personalized advice.
"""
        
        elif 'portfolio' in query_lower or 'diversif' in query_lower:
            return """
**Portfolio Diversification Guide**

**Asset Allocation Strategies**:

**Conservative Portfolio (Low Risk)**:
- 60% Bonds
- 30% Large-cap stocks
- 10% Cash/Short-term investments

**Moderate Portfolio (Balanced)**:
- 50% Stocks
- 40% Bonds
- 10% Alternatives (REITs, commodities)

**Aggressive Portfolio (High Growth)**:
- 80% Stocks (mix of large, mid, small-cap)
- 15% Bonds
- 5% Alternatives

**Sector Diversification**:
- Technology: 20-30%
- Healthcare: 10-15%
- Financial: 10-15%
- Consumer: 10-15%
- Industrial: 10-15%
- Others: 15-25%

**Geographic Diversification**:
- Domestic: 70-80%
- International: 20-30%

**Disclaimer**: Asset allocation should match your risk tolerance and investment goals. Consult a financial advisor.
"""
        
        else:
            return """
**AI Market Analyst Response**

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

**Disclaimer**: All analysis is for educational purposes. Consult a financial advisor for investment decisions.
"""
    
    def handle_quick_query(self, query):
        """
        Handle quick query buttons
        
        Args:
            query (str): The query to process
        """
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": query})
        
        # Generate AI response
        with st.spinner("Analyzing..."):
            # Get market context
            context = self.get_market_context(query)
            
            # Generate response
            response = self.generate_response(query, context)
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Rerun to show the new messages
        st.rerun()
    
    def chat_interface(self):
        """
        Create Streamlit chat interface
        """
        st.markdown("## DHAN-ANUMAAN AI Analyst")
        
        # Quick query buttons
        st.markdown("### Quick Questions")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("Analyze Apple", key="quick_aapl"):
                self.handle_quick_query("Analyze Apple stock")
            if st.button("Analyze Tesla", key="quick_tsla"):
                self.handle_quick_query("Analyze Tesla stock")
            if st.button("Market Trend", key="quick_trend"):
                self.handle_quick_query("What's the current market trend?")
        
        with col2:
            if st.button("Explain RSI", key="quick_rsi"):
                self.handle_quick_query("Explain RSI indicator")
            if st.button("Explain MACD", key="quick_macd"):
                self.handle_quick_query("Explain MACD indicator")
            if st.button("Crypto Outlook", key="quick_crypto"):
                self.handle_quick_query("What's the cryptocurrency market outlook?")
        
        with col3:
            if st.button("Risk Assessment", key="quick_risk"):
                self.handle_quick_query("What are the main risks in investing?")
            if st.button("Investment Tips", key="quick_tips"):
                self.handle_quick_query("Give me some investment tips")
            if st.button("Portfolio Advice", key="quick_portfolio"):
                self.handle_quick_query("How should I diversify my portfolio?")
        
        st.markdown("---")
        
        # Stock symbol selector
        st.markdown("### Quick Stock Analysis")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            selected_stock = st.selectbox(
                "Select a stock to analyze:",
                ["AAPL", "MSFT", "GOOGL", "AMZN", "META", "TSLA", "NVDA", "NFLX", 
                 "JPM", "BAC", "WFC", "GS", "MS", "C", "AXP", "V",
                 "JNJ", "PFE", "UNH", "ABBV", "MRK", "TMO", "ABT", "DHR",
                 "XOM", "CVX", "COP", "EOG", "SLB", "KMI", "WMB", "PSX",
                 "BTC-USD", "ETH-USD", "ADA-USD", "SOL-USD"],
                index=0
            )
        
        with col2:
            if st.button("Analyze Selected Stock", key="analyze_selected"):
                self.handle_quick_query(f"Analyze {selected_stock} stock")
        
        st.markdown("---")
        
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
                        st.markdown("**Current Market Data**")
                        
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
            st.markdown("### DHAN-ANUMAAN AI Features")
            
            if self.gemini_available:
                # Removed green success bar - AI is active silently
                st.info("AI Assistant Ready")
            else:
                st.warning("Demo Mode")
                st.info("Add Gemini API key for full AI capabilities")
            
            st.markdown("**Capabilities:**")
            st.markdown("- Stock analysis")
            st.markdown("- Market trends")
            st.markdown("- Technical indicators")
            st.markdown("- Investment insights")
            st.markdown("- Risk assessment")
            
            st.markdown("**Quick Features:**")
            st.markdown("- Quick question buttons")
            st.markdown("- Stock selector dropdown")
            st.markdown("- Custom chat input")
            st.markdown("- Real-time market data")
            
            st.markdown("**Example Questions:**")
            st.markdown("- 'Analyze AAPL stock'")
            st.markdown("- 'What's the market trend?'")
            st.markdown("- 'Explain RSI indicator'")
            st.markdown("- 'Should I buy Tesla?'")
            
            if st.button("Clear Chat History"):
                st.session_state.messages = []
                st.rerun()

# Example usage
if __name__ == "__main__":
    chatbot = MarketChatbot()
    chatbot.chat_interface()
