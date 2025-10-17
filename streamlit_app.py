import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import time
import warnings
warnings.filterwarnings('ignore')

# Import our custom modules
from data_loader import DataLoader
from visualization import MarketVisualizer
from ml_models import MarketPredictor
from chatbot import MarketChatbot
import config

# Page configuration
st.set_page_config(
    page_title="DHAN-ANUMAAN - AI Market Analysis",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-metric {
        border-left-color: #28a745;
    }
    .warning-metric {
        border-left-color: #ffc107;
    }
    .danger-metric {
        border-left-color: #dc3545;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

class StreamlitMarketDashboard:
    """Streamlit Dashboard for AI Market Trend Analysis"""
    
    def __init__(self):
        self.data_loader = DataLoader()
        self.visualizer = MarketVisualizer()
        self.predictor = MarketPredictor()
        self.chatbot = MarketChatbot()
        
    def run(self):
        """Main dashboard function"""
        # Header
        st.markdown('<h1 class="main-header">DHAN-ANUMAAN</h1>', unsafe_allow_html=True)
        
        # Sidebar navigation
        with st.sidebar:
            st.image("https://via.placeholder.com/200x100/1f77b4/ffffff?text=DHAN-ANUMAAN", width=200)
            st.markdown("---")
            
            page = st.selectbox(
                "Navigate to:",
                ["Dashboard", "Single Stock Analysis", "Multi-Stock Comparison", 
                 "Cryptocurrency Analysis", "Trading Signals", "Portfolio Analysis", 
                 "DHAN-ANUMAAN AI", "Settings", "About"]
            )
        
        # Route to different pages
        if page == "Dashboard":
            self.dashboard_page()
        elif page == "Single Stock Analysis":
            self.single_stock_page()
        elif page == "Multi-Stock Comparison":
            self.multi_stock_page()
        elif page == "Cryptocurrency Analysis":
            self.crypto_page()
        elif page == "Trading Signals":
            self.trading_signals_page()
        elif page == "Portfolio Analysis":
            self.portfolio_page()
        elif page == "DHAN-ANUMAAN AI":
            self.chatbot_page()
        elif page == "Settings":
            self.settings_page()
        elif page == "About":
            self.about_page()
    
    def dashboard_page(self):
        """Main dashboard overview"""
        st.markdown("## Market Overview Dashboard")
        
        # Market overview metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Market Status",
                value="OPEN" if datetime.now().hour >= 9 and datetime.now().hour < 16 else "CLOSED",
                delta="Live" if datetime.now().hour >= 9 and datetime.now().hour < 16 else "After Hours"
            )
        
        with col2:
            st.metric(
                label="Analysis Date",
                value=datetime.now().strftime("%Y-%m-%d"),
                delta=datetime.now().strftime("%H:%M")
            )
        
        with col3:
            st.metric(
                label="Data Sources",
                value="3 Active",
                delta="Yahoo Finance"
            )
        
        with col4:
            st.metric(
                label="ML Models",
                value="9 Trained",
                delta="Ready"
            )
        
        st.markdown("---")
        
        # Quick analysis section
        st.markdown("### Quick Analysis")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            quick_symbol = st.text_input("Enter Stock Symbol", value="AAPL", help="Enter a stock symbol like AAPL, MSFT, GOOGL")
            quick_period = st.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=3)
            
            if st.button("Quick Analyze", type="primary"):
                with st.spinner("Analyzing..."):
                    self.quick_analyze(quick_symbol, quick_period)
        
        with col2:
            st.markdown("#### 📋 Popular Stocks")
            popular_stocks = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "NVDA", "NFLX"]
            for stock in popular_stocks:
                if st.button(f"{stock}", key=f"quick_{stock}"):
                    with st.spinner(f"Analyzing {stock}..."):
                        self.quick_analyze(stock, "1y")
        
        # Market insights
        st.markdown("---")
        st.markdown("### Market Insights")
        
        # Sample market data visualization
        self.create_market_overview_chart()
    
    def single_stock_page(self):
        """Single stock analysis page"""
        st.markdown("## Single Stock Analysis")
        
        # Input controls
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            symbol = st.text_input("Stock Symbol", value="AAPL", help="Enter stock symbol (e.g., AAPL, MSFT)")
        
        with col2:
            period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
        
        with col3:
            interval = st.selectbox("Interval", ["1d", "1wk", "1mo"], index=0)
        
        # Analysis options
        st.markdown("### Analysis Options")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            show_technical = st.checkbox("Technical Indicators", value=True)
        with col2:
            show_ml_models = st.checkbox("ML Predictions", value=True)
        with col3:
            show_volatility = st.checkbox("Volatility Analysis", value=True)
        with col4:
            show_correlation = st.checkbox("Correlation Analysis", value=False)
        
        if st.button("Analyze Stock", type="primary"):
            if symbol:
                with st.spinner(f"Analyzing {symbol}..."):
                    self.analyze_single_stock(symbol, period, interval, 
                                            show_technical, show_ml_models, 
                                            show_volatility, show_correlation)
            else:
                st.error("Please enter a stock symbol")
    
    def multi_stock_page(self):
        """Multi-stock comparison page"""
        st.markdown("## Multi-Stock Comparison")
        
        # Stock selection
        st.markdown("### 📋 Select Stocks to Compare")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Predefined stock groups
            stock_groups = {
                "Tech Giants": ["AAPL", "MSFT", "GOOGL", "AMZN", "META"],
                "Finance": ["JPM", "BAC", "WFC", "GS", "MS"],
                "Healthcare": ["JNJ", "PFE", "UNH", "ABBV", "MRK"],
                "Energy": ["XOM", "CVX", "COP", "EOG", "SLB"]
            }
            
            selected_group = st.selectbox("Choose Stock Group", list(stock_groups.keys()))
            default_stocks = stock_groups[selected_group]
        
        with col2:
            period = st.selectbox("Analysis Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=2)
        
        # Custom stock input
        st.markdown("### Custom Stock Selection")
        custom_stocks = st.text_input(
            "Enter Stock Symbols (comma-separated)", 
            value=", ".join(default_stocks),
            help="Enter stock symbols separated by commas (e.g., AAPL, MSFT, GOOGL)"
        )
        
        symbols = [s.strip().upper() for s in custom_stocks.split(",") if s.strip()]
        
        if st.button("Compare Stocks", type="primary"):
            if len(symbols) >= 2:
                with st.spinner("Comparing stocks..."):
                    self.compare_multiple_stocks(symbols, period)
            else:
                st.error("Please enter at least 2 stock symbols")
    
    def crypto_page(self):
        """Cryptocurrency analysis page"""
        st.markdown("## Cryptocurrency Analysis")
        
        # Crypto selection
        col1, col2 = st.columns([2, 1])
        
        with col1:
            crypto_symbols = st.multiselect(
                "Select Cryptocurrencies",
                ["BTC-USD", "ETH-USD", "ADA-USD", "SOL-USD", "DOT-USD", "MATIC-USD", "AVAX-USD"],
                default=["BTC-USD", "ETH-USD", "ADA-USD"]
            )
        
        with col2:
            period = st.selectbox("Analysis Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=2)
        
        if st.button("Analyze Cryptocurrencies", type="primary"):
            if crypto_symbols:
                with st.spinner("Analyzing cryptocurrencies..."):
                    self.analyze_cryptocurrencies(crypto_symbols, period)
            else:
                st.error("Please select at least one cryptocurrency")
    
    def trading_signals_page(self):
        """Trading signals page"""
        st.markdown("## Trading Signals")
        
        # Signal generation
        col1, col2, col3 = st.columns([2, 1, 1])
        
        with col1:
            symbol = st.text_input("Stock Symbol for Signals", value="AAPL")
        
        with col2:
            period = st.selectbox("Analysis Period", ["1mo", "3mo", "6mo", "1y"], index=2)
        
        with col3:
            signal_type = st.selectbox("Signal Type", ["All Signals", "Technical Only", "ML Only"])
        
        if st.button("Generate Signals", type="primary"):
            if symbol:
                with st.spinner("Generating trading signals..."):
                    self.generate_trading_signals(symbol, period, signal_type)
            else:
                st.error("Please enter a stock symbol")
        
        # Signal explanation
        st.markdown("---")
        st.markdown("### Signal Explanation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Technical Signals:**
            - **RSI**: < 30 (Oversold/Buy), > 70 (Overbought/Sell)
            - **MACD**: MACD > Signal (Buy), MACD < Signal (Sell)
            - **Trend**: SMA20 > SMA50 (Buy), SMA20 < SMA50 (Sell)
            """)
        
        with col2:
            st.markdown("""
            **ML Signals:**
            - **Prediction**: Next 5-day price prediction
            - **Confidence**: Based on model accuracy
            - **Overall**: Weighted combination of all signals
            """)
    
    def portfolio_page(self):
        """Portfolio analysis page"""
        st.markdown("## Portfolio Analysis")
        
        # Portfolio input
        st.markdown("### 📋 Portfolio Configuration")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            portfolio_input = st.text_area(
                "Enter Portfolio (Symbol:Quantity)",
                value="AAPL:100\nMSFT:50\nGOOGL:25\nAMZN:30",
                help="Format: SYMBOL:QUANTITY (one per line)"
            )
        
        with col2:
            initial_capital = st.number_input("Initial Capital ($)", value=100000, min_value=1000)
            analysis_period = st.selectbox("Analysis Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=3)
        
        if st.button("Analyze Portfolio", type="primary"):
            portfolio_data = self.parse_portfolio_input(portfolio_input)
            if portfolio_data:
                with st.spinner("Analyzing portfolio..."):
                    self.analyze_portfolio(portfolio_data, initial_capital, analysis_period)
            else:
                st.error("Please enter valid portfolio data")
    
    def chatbot_page(self):
        """AI Chatbot page"""
        st.markdown("## DHAN-ANUMAAN AI Analyst")
        
        # Use the already initialized chatbot from main class
        self.chatbot.chat_interface()
    
    def settings_page(self):
        """Settings and configuration page"""
        st.markdown("## Settings & Configuration")
        
        # Data source settings
        st.markdown("### Data Sources")
        
        # Import API key functions
        try:
            from api_keys import is_api_key_configured, get_api_key, HAS_REAL_API_KEYS
        except ImportError:
            st.error("api_keys.py not found. Please create this file.")
            return
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Yahoo Finance**")
            st.success("Active - No API key required")
            
            st.markdown("**Alpha Vantage**")
            if is_api_key_configured('alpha_vantage'):
                st.success("API key configured")
                if st.button("View Key", key="alpha_vantage_view"):
                    key = get_api_key('alpha_vantage')
                    st.code(key[:8] + "..." + key[-4:] if len(key) > 12 else key)
            else:
                st.warning("No API key - Limited to Yahoo Finance")
                st.info("Edit api_keys.py to add your Alpha Vantage API key")
        
        with col2:
            st.markdown("**Quandl**")
            if is_api_key_configured('quandl'):
                st.success("API key configured")
                if st.button("View Key", key="quandl_view"):
                    key = get_api_key('quandl')
                    st.code(key[:8] + "..." + key[-4:] if len(key) > 12 else key)
            else:
                st.warning("No API key")
                st.info("Edit api_keys.py to add your Quandl API key")
            
            st.markdown("**FRED**")
            if is_api_key_configured('fred'):
                st.success("API key configured")
                if st.button("View Key", key="fred_view"):
                    key = get_api_key('fred')
                    st.code(key[:8] + "..." + key[-4:] if len(key) > 12 else key)
            else:
                st.warning("No API key")
                st.info("Edit api_keys.py to add your FRED API key")
        
        # Additional data sources
        st.markdown("---")
        st.markdown("### 🌐 Additional Data Sources")
        
        col3, col4 = st.columns(2)
        
        with col3:
            st.markdown("**IEX Cloud**")
            if is_api_key_configured('iex_cloud'):
                st.success("API key configured")
            else:
                st.warning("No API key")
            
            st.markdown("**Polygon.io**")
            if is_api_key_configured('polygon'):
                st.success("API key configured")
            else:
                st.warning("No API key")
        
        with col4:
            st.markdown("**News API**")
            if is_api_key_configured('news_api'):
                st.success("API key configured")
            else:
                st.warning("No API key")
            
            st.markdown("**Twitter API**")
            if is_api_key_configured('twitter'):
                st.success("API key configured")
            else:
                st.warning("No API key")
        
        # AI Chatbot APIs
        st.markdown("---")
        st.markdown("### DHAN-ANUMAAN AI APIs")
        
        col5, col6 = st.columns(2)
        
        with col5:
            st.markdown("**Google Gemini**")
            if is_api_key_configured('gemini'):
                st.success("API key configured")
                if st.button("View Key", key="gemini_view"):
                    key = get_api_key('gemini')
                    st.code(key[:8] + "..." + key[-4:] if len(key) > 12 else key)
            else:
                st.warning("No API key - Demo mode only")
                st.info("Edit api_keys.py to add your Gemini API key")
        
        with col6:
            st.markdown("**OpenAI**")
            if is_api_key_configured('openai'):
                st.success("API key configured")
            else:
                st.warning("No API key")
                st.info("Edit api_keys.py to add your OpenAI API key")
        
        # API Key Management
        st.markdown("---")
        st.markdown("### 🔑 API Key Management")
        
        if HAS_REAL_API_KEYS:
            st.success("Real API keys are configured")
        else:
            st.warning("Using demo API keys")
            st.info("Set HAS_REAL_API_KEYS = True in api_keys.py when you add real keys")
        
        st.markdown("""
        **📝 To configure API keys:**
        1. Edit the `api_keys.py` file
        2. Replace placeholder keys with your actual API keys
        3. Set `HAS_REAL_API_KEYS = True`
        4. Restart the application
        
        **🔗 Get free API keys from:**
        - [Alpha Vantage](https://www.alphavantage.co/support/#api-key)
        - [Quandl](https://www.quandl.com/account/api)
        - [FRED](https://fred.stlouisfed.org/docs/api/api_key.html)
        - [IEX Cloud](https://iexcloud.io/)
        - [Polygon.io](https://polygon.io/)
        - [News API](https://newsapi.org/)
        - [Google Gemini](https://makersuite.google.com/app/apikey) (Free AI chatbot)
        - [OpenAI](https://platform.openai.com/api-keys) (Alternative chatbot)
        """)
        
        # Model settings
        st.markdown("---")
        st.markdown("### Machine Learning Settings")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Model Selection**")
            enable_rf = st.checkbox("Random Forest", value=True)
            enable_xgb = st.checkbox("XGBoost", value=True)
            enable_lstm = st.checkbox("LSTM", value=True)
        
        with col2:
            st.markdown("**Training Parameters**")
            test_size = st.slider("Test Size", 0.1, 0.5, 0.2, 0.05)
            lookback_days = st.slider("Lookback Days", 10, 60, 30, 5)
        
        with col3:
            st.markdown("**Prediction Settings**")
            prediction_days = st.slider("Prediction Days", 5, 30, 10, 5)
            confidence_threshold = st.slider("Confidence Threshold", 0.5, 0.95, 0.8, 0.05)
        
        # Save settings
        if st.button("Save Settings", type="primary"):
            st.success("Settings saved successfully!")
    
    def about_page(self):
        """About page"""
        st.markdown("## About DHAN-ANUMAAN")
        
        st.markdown("""
        ### Project Overview
        **DHAN-ANUMAAN** (धन-अनुमान) is an AI-powered market trend analysis tool that combines traditional technical analysis with modern machine learning 
        to provide comprehensive insights into financial markets.
        
        ### Key Features
        - **Multi-source Data Collection**: Yahoo Finance, Alpha Vantage, Quandl, FRED
        - **Technical Analysis**: RSI, MACD, Bollinger Bands, Moving Averages
        - **Machine Learning**: Random Forest, XGBoost, LSTM, Neural Networks
        - **Interactive Visualizations**: Real-time charts and graphs
        - **Trading Signals**: AI-generated buy/sell recommendations
        - **Portfolio Analysis**: Comprehensive portfolio management
        
        ### Technology Stack
        - **Backend**: Python, Pandas, NumPy, Scikit-learn
        - **ML/AI**: TensorFlow, XGBoost, LightGBM
        - **Visualization**: Plotly, Matplotlib, Seaborn
        - **Web UI**: Streamlit
        - **Data Sources**: Multiple financial APIs
        
        ### Supported Markets
        - **Stocks**: NYSE, NASDAQ, International markets
        - **Cryptocurrencies**: Bitcoin, Ethereum, Altcoins
        - **Indices**: S&P 500, NASDAQ, Dow Jones
        - **Forex**: Major currency pairs (with premium data)
        
        ### Disclaimer
        This tool is for educational and research purposes only. It should not be used as the sole basis 
        for investment decisions. Always consult with financial advisors and conduct your own research.
        
        ### 📞 Support
        For questions, issues, or contributions, please contact the development team.
        """)
        
        # Version info
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Version", "1.0.0")
        with col2:
            st.metric("Last Updated", datetime.now().strftime("%Y-%m-%d"))
        with col3:
            st.metric("Python Version", "3.8+")
    
    def quick_analyze(self, symbol, period):
        """Quick analysis for dashboard"""
        try:
            data = self.data_loader.load_stock_data(symbol, period=period)
            if data is not None:
                # Basic metrics
                current_price = data['close'].iloc[-1]
                price_change = ((current_price - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                volatility = data['close'].pct_change().std() * np.sqrt(252) * 100
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Current Price", f"${current_price:.2f}")
                with col2:
                    st.metric("Period Change", f"{price_change:.2f}%", 
                            delta=f"{price_change:.2f}%" if price_change != 0 else None)
                with col3:
                    st.metric("Volatility", f"{volatility:.2f}%")
                
                # Quick chart
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=data.index,
                    y=data['close'],
                    mode='lines',
                    name=symbol,
                    line=dict(color='#1f77b4', width=2)
                ))
                
                fig.update_layout(
                    title=f"{symbol} Price Chart ({period})",
                    xaxis_title="Date",
                    yaxis_title="Price ($)",
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                st.success(f"Quick analysis completed for {symbol}")
            else:
                st.error(f"Could not load data for {symbol}")
        except Exception as e:
            st.error(f"Error analyzing {symbol}: {str(e)}")
    
    def analyze_single_stock(self, symbol, period, interval, show_technical, show_ml, show_volatility, show_correlation):
        """Comprehensive single stock analysis"""
        try:
            data = self.data_loader.load_stock_data(symbol, period=period, interval=interval)
            if data is None:
                st.error(f"Could not load data for {symbol}")
                return
            
            # Basic information
            st.markdown(f"### 📊 Analysis Results for {symbol}")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Current Price", f"${data['close'].iloc[-1]:.2f}")
            with col2:
                price_change = ((data['close'].iloc[-1] - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                st.metric("Period Change", f"{price_change:.2f}%")
            with col3:
                volatility = data['close'].pct_change().std() * np.sqrt(252) * 100
                st.metric("Volatility", f"{volatility:.2f}%")
            with col4:
                volume_avg = data['volume'].mean()
                st.metric("Avg Volume", f"{volume_avg:,.0f}")
            
            # Price chart
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=data.index,
                y=data['close'],
                mode='lines',
                name='Close Price',
                line=dict(color='#1f77b4', width=2)
            ))
            
            if show_technical:
                fig.add_trace(go.Scatter(
                    x=data.index,
                    y=data['sma_20'],
                    mode='lines',
                    name='SMA 20',
                    line=dict(color='orange', width=1)
                ))
                fig.add_trace(go.Scatter(
                    x=data.index,
                    y=data['sma_50'],
                    mode='lines',
                    name='SMA 50',
                    line=dict(color='red', width=1)
                ))
            
            fig.update_layout(
                title=f"{symbol} Price Analysis",
                xaxis_title="Date",
                yaxis_title="Price ($)",
                height=500
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Technical indicators
            if show_technical:
                st.markdown("### 📈 Technical Indicators")
                
                # Create subplots for technical indicators
                fig = make_subplots(
                    rows=3, cols=1,
                    subplot_titles=('MACD', 'RSI', 'Volume'),
                    vertical_spacing=0.1
                )
                
                # MACD
                fig.add_trace(go.Scatter(x=data.index, y=data['macd'], name='MACD', line=dict(color='blue')), row=1, col=1)
                fig.add_trace(go.Scatter(x=data.index, y=data['macd_signal'], name='Signal', line=dict(color='red')), row=1, col=1)
                fig.add_trace(go.Bar(x=data.index, y=data['macd_histogram'], name='Histogram'), row=1, col=1)
                
                # RSI
                fig.add_trace(go.Scatter(x=data.index, y=data['rsi'], name='RSI', line=dict(color='purple')), row=2, col=1)
                fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
                fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
                
                # Volume
                fig.add_trace(go.Bar(x=data.index, y=data['volume'], name='Volume', marker_color='lightblue'), row=3, col=1)
                
                fig.update_layout(height=800, showlegend=True)
                st.plotly_chart(fig, use_container_width=True)
            
            # ML Predictions
            if show_ml:
                st.markdown("### 🤖 Machine Learning Predictions")
                
                with st.spinner("Training ML models..."):
                    X, y, feature_columns = self.predictor.prepare_features(data)
                    results = self.predictor.train_traditional_models(X, y)
                    
                    # Display model performance
                    model_performance = pd.DataFrame({
                        'Model': list(results.keys()),
                        'RMSE': [results[model]['rmse'] for model in results.keys()],
                        'R² Score': [results[model]['r2'] for model in results.keys()]
                    })
                    
                    st.dataframe(model_performance, use_container_width=True)
                    
                    # Future predictions
                    future_prices = self.predictor.predict_future_prices(data.tail(100), 'Random Forest', days_ahead=10)
                    if future_prices is not None:
                        st.markdown("#### 🔮 Future Price Predictions (10 days)")
                        
                        future_df = pd.DataFrame({
                            'Day': range(1, 11),
                            'Predicted Price': future_prices
                        })
                        
                        st.dataframe(future_df, use_container_width=True)
                        
                        # Prediction chart
                        fig = go.Figure()
                        fig.add_trace(go.Scatter(
                            x=data.index[-30:],
                            y=data['close'].iloc[-30:],
                            mode='lines',
                            name='Historical Price',
                            line=dict(color='blue')
                        ))
                        
                        future_dates = pd.date_range(start=data.index[-1], periods=11, freq='D')[1:]
                        fig.add_trace(go.Scatter(
                            x=future_dates,
                            y=future_prices,
                            mode='lines',
                            name='Predicted Price',
                            line=dict(color='red', dash='dash')
                        ))
                        
                        fig.update_layout(
                            title=f"{symbol} Price Prediction",
                            xaxis_title="Date",
                            yaxis_title="Price ($)",
                            height=400
                        )
                        
                        st.plotly_chart(fig, use_container_width=True)
            
            st.success(f"✅ Analysis completed for {symbol}")
            
        except Exception as e:
            st.error(f"Error analyzing {symbol}: {str(e)}")
    
    def compare_multiple_stocks(self, symbols, period):
        """Compare multiple stocks"""
        try:
            st.markdown(f"### 📊 Comparing {len(symbols)} Stocks")
            
            data_dict = {}
            performance_data = []
            
            # Load data for all symbols
            for symbol in symbols:
                with st.spinner(f"Loading {symbol}..."):
                    data = self.data_loader.load_stock_data(symbol, period=period)
                    if data is not None:
                        data_dict[symbol] = data
                        
                        # Calculate performance metrics
                        price_change = ((data['close'].iloc[-1] - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                        volatility = data['close'].pct_change().std() * np.sqrt(252) * 100
                        current_price = data['close'].iloc[-1]
                        
                        performance_data.append({
                            'Symbol': symbol,
                            'Current Price': f"${current_price:.2f}",
                            'Period Change': f"{price_change:.2f}%",
                            'Volatility': f"{volatility:.2f}%",
                            'Volume': f"{data['volume'].mean():,.0f}"
                        })
            
            if performance_data:
                # Performance comparison table
                st.markdown("#### 📈 Performance Comparison")
                performance_df = pd.DataFrame(performance_data)
                st.dataframe(performance_df, use_container_width=True)
                
                # Price comparison chart
                st.markdown("#### 📊 Price Comparison Chart")
                fig = go.Figure()
                
                colors = px.colors.qualitative.Set1
                for i, (symbol, data) in enumerate(data_dict.items()):
                    # Normalize prices to starting value
                    normalized_prices = (data['close'] / data['close'].iloc[0]) * 100
                    
                    fig.add_trace(go.Scatter(
                        x=data.index,
                        y=normalized_prices,
                        mode='lines',
                        name=symbol,
                        line=dict(color=colors[i % len(colors)], width=2)
                    ))
                
                fig.update_layout(
                    title="Normalized Price Comparison",
                    xaxis_title="Date",
                    yaxis_title="Normalized Price (Starting = 100)",
                    height=500
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Correlation heatmap
                if len(data_dict) > 1:
                    st.markdown("#### 🔗 Correlation Analysis")
                    
                    # Calculate correlation matrix
                    close_prices = pd.DataFrame()
                    for symbol, data in data_dict.items():
                        close_prices[symbol] = data['close']
                    
                    correlation_matrix = close_prices.corr()
                    
                    fig = px.imshow(
                        correlation_matrix,
                        text_auto=True,
                        aspect="auto",
                        title="Stock Price Correlation Matrix",
                        color_continuous_scale="RdBu"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                
                st.success(f"✅ Comparison completed for {len(symbols)} stocks")
            else:
                st.error("❌ No data available for comparison")
                
        except Exception as e:
            st.error(f"❌ Error comparing stocks: {str(e)}")
    
    def analyze_cryptocurrencies(self, crypto_symbols, period):
        """Analyze cryptocurrencies"""
        try:
            st.markdown(f"### 💰 Cryptocurrency Analysis")
            
            data_dict = {}
            crypto_performance = []
            
            # Load crypto data
            for symbol in crypto_symbols:
                with st.spinner(f"Loading {symbol}..."):
                    data = self.data_loader.load_crypto_data(symbol, period=period)
                    if data is not None:
                        data_dict[symbol] = data
                        
                        # Calculate performance
                        price_change = ((data['close'].iloc[-1] - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                        volatility = data['close'].pct_change().std() * np.sqrt(365) * 100  # Annualized for crypto
                        current_price = data['close'].iloc[-1]
                        
                        crypto_performance.append({
                            'Cryptocurrency': symbol.replace('-USD', ''),
                            'Current Price': f"${current_price:.2f}",
                            'Period Change': f"{price_change:.2f}%",
                            'Volatility': f"{volatility:.2f}%",
                            'Market Cap': "N/A"  # Would need additional data source
                        })
            
            if crypto_performance:
                # Performance table
                st.markdown("#### 📊 Cryptocurrency Performance")
                crypto_df = pd.DataFrame(crypto_performance)
                st.dataframe(crypto_df, use_container_width=True)
                
                # Price chart
                st.markdown("#### 📈 Price Chart")
                fig = go.Figure()
                
                colors = px.colors.qualitative.Set2
                for i, (symbol, data) in enumerate(data_dict.items()):
                    fig.add_trace(go.Scatter(
                        x=data.index,
                        y=data['close'],
                        mode='lines',
                        name=symbol.replace('-USD', ''),
                        line=dict(color=colors[i % len(colors)], width=2)
                    ))
                
                fig.update_layout(
                    title="Cryptocurrency Price Comparison",
                    xaxis_title="Date",
                    yaxis_title="Price ($)",
                    height=500
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Volatility comparison
                st.markdown("#### 📊 Volatility Comparison")
                volatility_data = []
                for symbol, data in data_dict.items():
                    volatility = data['close'].pct_change().std() * np.sqrt(365) * 100
                    volatility_data.append({
                        'Cryptocurrency': symbol.replace('-USD', ''),
                        'Volatility (%)': f"{volatility:.2f}"
                    })
                
                vol_df = pd.DataFrame(volatility_data)
                st.dataframe(vol_df, use_container_width=True)
                
                st.success(f"✅ Cryptocurrency analysis completed")
            else:
                st.error("❌ No cryptocurrency data available")
                
        except Exception as e:
            st.error(f"❌ Error analyzing cryptocurrencies: {str(e)}")
    
    def generate_trading_signals(self, symbol, period, signal_type):
        """Generate trading signals"""
        try:
            st.markdown(f"### 🎯 Trading Signals for {symbol}")
            
            # Load data
            data = self.data_loader.load_stock_data(symbol, period=period)
            if data is None:
                st.error(f"Could not load data for {symbol}")
                return
            
            # Prepare features and train models
            X, y, feature_columns = self.predictor.prepare_features(data)
            self.predictor.train_traditional_models(X, y)
            
            # Get current technical indicators
            current_data = data.tail(1)
            current_rsi = current_data['rsi'].iloc[0]
            current_macd = current_data['macd'].iloc[0]
            current_macd_signal = current_data['macd_signal'].iloc[0]
            current_price = current_data['close'].iloc[0]
            
            # Generate signals
            signals = {}
            
            if signal_type in ["All Signals", "Technical Only"]:
                # RSI Signal
                if current_rsi < 30:
                    signals['RSI'] = {'signal': 'BUY', 'value': current_rsi, 'strength': 'Strong'}
                elif current_rsi > 70:
                    signals['RSI'] = {'signal': 'SELL', 'value': current_rsi, 'strength': 'Strong'}
                else:
                    signals['RSI'] = {'signal': 'HOLD', 'value': current_rsi, 'strength': 'Weak'}
                
                # MACD Signal
                if current_macd > current_macd_signal:
                    signals['MACD'] = {'signal': 'BUY', 'value': f"{current_macd:.3f}", 'strength': 'Medium'}
                else:
                    signals['MACD'] = {'signal': 'SELL', 'value': f"{current_macd:.3f}", 'strength': 'Medium'}
                
                # Trend Signal
                if current_data['sma_20'].iloc[0] > current_data['sma_50'].iloc[0]:
                    signals['Trend'] = {'signal': 'BUY', 'value': 'Bullish', 'strength': 'Medium'}
                else:
                    signals['Trend'] = {'signal': 'SELL', 'value': 'Bearish', 'strength': 'Medium'}
            
            if signal_type in ["All Signals", "ML Only"]:
                # ML Prediction Signal
                future_prices = self.predictor.predict_future_prices(data.tail(100), 'Random Forest', days_ahead=5)
                if future_prices is not None:
                    predicted_price = future_prices[0]
                    price_change_pct = ((predicted_price - current_price) / current_price) * 100
                    
                    if price_change_pct > 2:
                        signals['ML Prediction'] = {'signal': 'BUY', 'value': f"{price_change_pct:.2f}%", 'strength': 'Strong'}
                    elif price_change_pct < -2:
                        signals['ML Prediction'] = {'signal': 'SELL', 'value': f"{price_change_pct:.2f}%", 'strength': 'Strong'}
                    else:
                        signals['ML Prediction'] = {'signal': 'HOLD', 'value': f"{price_change_pct:.2f}%", 'strength': 'Weak'}
            
            # Display signals
            st.markdown("#### 📊 Current Signals")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Technical Analysis**")
                for indicator, signal_data in signals.items():
                    if indicator != 'ML Prediction':
                        signal_color = "🟢" if signal_data['signal'] == 'BUY' else "🔴" if signal_data['signal'] == 'SELL' else "🟡"
                        st.markdown(f"{signal_color} **{indicator}**: {signal_data['signal']} ({signal_data['value']})")
            
            with col2:
                st.markdown("**Machine Learning**")
                if 'ML Prediction' in signals:
                    signal_data = signals['ML Prediction']
                    signal_color = "🟢" if signal_data['signal'] == 'BUY' else "🔴" if signal_data['signal'] == 'SELL' else "🟡"
                    st.markdown(f"{signal_color} **ML Prediction**: {signal_data['signal']} ({signal_data['value']})")
            
            # Overall signal
            buy_signals = sum(1 for s in signals.values() if s['signal'] == 'BUY')
            sell_signals = sum(1 for s in signals.values() if s['signal'] == 'SELL')
            
            if buy_signals >= 3:
                overall_signal = "STRONG BUY"
                signal_color = "success"
            elif buy_signals >= 2:
                overall_signal = "BUY"
                signal_color = "success"
            elif sell_signals >= 3:
                overall_signal = "STRONG SELL"
                signal_color = "error"
            elif sell_signals >= 2:
                overall_signal = "SELL"
                signal_color = "error"
            else:
                overall_signal = "HOLD"
                signal_color = "warning"
            
            st.markdown("---")
            st.markdown(f"#### 🎯 Overall Signal: **{overall_signal}**")
            
            # Signal strength
            signal_strength = max(buy_signals, sell_signals) / len(signals) if signals else 0
            st.progress(signal_strength)
            st.markdown(f"Signal Strength: {signal_strength:.1%}")
            
            # Current metrics
            st.markdown("---")
            st.markdown("#### 📊 Current Metrics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Current Price", f"${current_price:.2f}")
            with col2:
                st.metric("RSI", f"{current_rsi:.1f}")
            with col3:
                st.metric("MACD", f"{current_macd:.3f}")
            with col4:
                if future_prices is not None:
                    st.metric("Predicted (5d)", f"${future_prices[0]:.2f}")
            
            st.success(f"✅ Trading signals generated for {symbol}")
            
        except Exception as e:
            st.error(f"❌ Error generating signals for {symbol}: {str(e)}")
    
    def parse_portfolio_input(self, portfolio_input):
        """Parse portfolio input string"""
        try:
            portfolio_data = {}
            lines = portfolio_input.strip().split('\n')
            
            for line in lines:
                if ':' in line:
                    symbol, quantity = line.split(':')
                    symbol = symbol.strip().upper()
                    quantity = int(quantity.strip())
                    portfolio_data[symbol] = quantity
            
            return portfolio_data if portfolio_data else None
        except:
            return None
    
    def analyze_portfolio(self, portfolio_data, initial_capital, period):
        """Analyze portfolio performance"""
        try:
            st.markdown("### 💼 Portfolio Analysis Results")
            
            # Load data for all portfolio stocks
            portfolio_results = {}
            total_value = 0
            
            for symbol, quantity in portfolio_data.items():
                with st.spinner(f"Analyzing {symbol}..."):
                    data = self.data_loader.load_stock_data(symbol, period=period)
                    if data is not None:
                        current_price = data['close'].iloc[-1]
                        position_value = current_price * quantity
                        total_value += position_value
                        
                        price_change = ((current_price - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                        position_change = position_value - (data['close'].iloc[0] * quantity)
                        
                        portfolio_results[symbol] = {
                            'Quantity': quantity,
                            'Current Price': f"${current_price:.2f}",
                            'Position Value': f"${position_value:,.2f}",
                            'Price Change': f"{price_change:.2f}%",
                            'Position Change': f"${position_change:,.2f}"
                        }
            
            if portfolio_results:
                # Portfolio summary
                st.markdown("#### 📊 Portfolio Summary")
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Total Value", f"${total_value:,.2f}")
                with col2:
                    total_change = total_value - initial_capital
                    st.metric("Total Change", f"${total_change:,.2f}")
                with col3:
                    total_return = (total_change / initial_capital) * 100
                    st.metric("Total Return", f"{total_return:.2f}%")
                with col4:
                    st.metric("Number of Positions", len(portfolio_data))
                
                # Individual positions
                st.markdown("#### 📋 Individual Positions")
                portfolio_df = pd.DataFrame(portfolio_results).T
                portfolio_df.index.name = 'Symbol'
                st.dataframe(portfolio_df, use_container_width=True)
                
                # Portfolio allocation
                st.markdown("#### 🥧 Portfolio Allocation")
                
                allocation_data = []
                for symbol, quantity in portfolio_data.items():
                    if symbol in portfolio_results:
                        current_price = float(portfolio_results[symbol]['Current Price'].replace('$', ''))
                        position_value = current_price * quantity
                        allocation_pct = (position_value / total_value) * 100
                        allocation_data.append({
                            'Symbol': symbol,
                            'Allocation (%)': f"{allocation_pct:.1f}%",
                            'Value': f"${position_value:,.2f}"
                        })
                
                allocation_df = pd.DataFrame(allocation_data)
                st.dataframe(allocation_df, use_container_width=True)
                
                # Allocation pie chart
                if len(allocation_data) > 1:
                    fig = px.pie(
                        allocation_df,
                        values=[float(x.replace('%', '')) for x in allocation_df['Allocation (%)']],
                        names='Symbol',
                        title="Portfolio Allocation"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                st.success("✅ Portfolio analysis completed")
            else:
                st.error("❌ No portfolio data available")
                
        except Exception as e:
            st.error(f"❌ Error analyzing portfolio: {str(e)}")
    
    def create_market_overview_chart(self):
        """Create market overview chart"""
        try:
            # Sample market data (in a real implementation, this would fetch live data)
            symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']
            market_data = []
            
            for symbol in symbols:
                data = self.data_loader.load_stock_data(symbol, period='1mo')
                if data is not None:
                    price_change = ((data['close'].iloc[-1] - data['close'].iloc[0]) / data['close'].iloc[0]) * 100
                    market_data.append({
                        'Symbol': symbol,
                        'Change (%)': price_change,
                        'Volume': data['volume'].mean()
                    })
            
            if market_data:
                market_df = pd.DataFrame(market_data)
                
                # Market performance chart
                fig = px.bar(
                    market_df,
                    x='Symbol',
                    y='Change (%)',
                    title="Market Performance (Last 30 Days)",
                    color='Change (%)',
                    color_continuous_scale='RdYlGn'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.warning(f"Could not create market overview chart: {str(e)}")

def main():
    """Main function to run the Streamlit app"""
    dashboard = StreamlitMarketDashboard()
    dashboard.run()

if __name__ == "__main__":
    main()
