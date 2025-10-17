# DHAN-ANUMAAN - AI Market Trend Analysis

**DHAN-ANUMAAN** (धन-अनुमान) - An intelligent AI-powered platform for comprehensive market trend analysis and investment insights.

## Features

- **Multi-source Data Collection**: Fetch data from Yahoo Finance, Alpha Vantage, and other sources
- **Technical Analysis**: Comprehensive technical indicators (RSI, MACD, Bollinger Bands, Moving Averages)
- **Machine Learning Models**: Multiple ML algorithms including Random Forest, XGBoost, LightGBM, LSTM
- **Interactive Visualizations**: Beautiful charts and graphs using Matplotlib, Seaborn, and Plotly
- **Trading Signals**: Generate buy/sell signals based on technical and ML analysis
- **Portfolio Analysis**: Analyze multiple stocks and portfolio performance
- **Cryptocurrency Support**: Analyze crypto markets alongside traditional stocks
- **🌐 Web Dashboard**: Interactive Streamlit web interface for easy analysis

## 📁 Project Structure

```
Market_Trend_Analysis/
├── data_loader.py          # Data collection and preprocessing
├── visualization.py        # Chart and graph creation
├── ml_models.py           # Machine learning models
├── main_analysis.py       # Main analysis script
├── streamlit_app.py       # Streamlit web dashboard
├── run_dashboard.py       # Dashboard launcher script
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── data/                # Data storage directory
├── models/              # Trained model storage
├── charts/              # Generated charts
├── results/             # Analysis results
└── logs/               # Log files
```

## Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd Market_Trend_Analysis
   ```

2. **Create and activate virtual environment**
   ```bash
   # Create virtual environment named 'market'
   python -m venv market
   
   # Activate environment (Windows)
   market\Scripts\activate
   
   # Activate environment (Linux/Mac)
   source market/bin/activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation**
   ```bash
   python check_environment.py
   ```

5. **Create necessary directories**
   ```bash
   mkdir data models charts results logs
   ```

## 🔧 Environment Management

### Quick Environment Setup (Windows)
```bash
# Use the provided batch file
activate_market.bat
```

### Environment Status Check
```bash
# Check if everything is working
python check_environment.py
```

### Manual Environment Commands
```bash
# Activate environment
market\Scripts\activate  # Windows
source market/bin/activate  # Linux/Mac

# Deactivate environment
deactivate

# Check installed packages
pip list

# Update packages
pip install --upgrade -r requirements.txt
```

## Data Sources

### Free Data Sources

#### 1. **Yahoo Finance (yfinance)**
- **Website**: https://finance.yahoo.com/
- **API**: `yfinance` Python library
- **Data Available**: 
  - Stock prices (OHLCV)
  - Cryptocurrency prices
  - Market indices
  - Historical data (up to several years)
- **Rate Limits**: 2000 requests/hour
- **Cost**: Free
- **Setup**: No API key required

#### 2. **Alpha Vantage**
- **Website**: https://www.alphavantage.co/
- **API**: REST API
- **Data Available**:
  - Real-time and historical stock data
  - Technical indicators
  - Fundamental data
  - Forex data
- **Rate Limits**: 5 requests/minute (free tier)
- **Cost**: Free tier available, paid plans from $25/month
- **Setup**: Requires free API key

#### 3. **Quandl (Nasdaq Data Link)**
- **Website**: https://www.quandl.com/
- **API**: REST API
- **Data Available**:
  - Stock prices
  - Economic indicators
  - Alternative data
- **Rate Limits**: 50 requests/day (free tier)
- **Cost**: Free tier available, paid plans available
- **Setup**: Requires free API key

#### 4. **FRED (Federal Reserve Economic Data)**
- **Website**: https://fred.stlouisfed.org/
- **API**: REST API
- **Data Available**:
  - Economic indicators (GDP, inflation, unemployment)
  - Interest rates
  - Federal funds rate
- **Rate Limits**: 120 requests/minute
- **Cost**: Free
- **Setup**: Requires free API key

### Premium Data Sources

#### 1. **Bloomberg API**
- **Cost**: $2000+/month
- **Data**: Real-time market data, news, analytics
- **Best for**: Professional traders and institutions

#### 2. **Refinitiv (formerly Thomson Reuters)**
- **Cost**: $1000+/month
- **Data**: Comprehensive financial data
- **Best for**: Professional analysis

#### 3. **IEX Cloud**
- **Cost**: $9/month for starter plan
- **Data**: Real-time and historical stock data
- **Best for**: Individual developers

#### 4. **Polygon.io**
- **Cost**: $99/month for starter plan
- **Data**: Real-time market data, options, forex
- **Best for**: Real-time trading applications

## Quick Start

### Web Dashboard (Recommended)

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Launch the web dashboard**
   ```bash
   # Option 1: Use the launcher script
   python run_dashboard.py
   
   # Option 2: Direct Streamlit command
   streamlit run streamlit_app.py
   ```

3. **Open your browser** and go to `http://localhost:8501`

The dashboard provides an intuitive web interface for all analysis features!

### 🌐 Streamlit Dashboard Features

The web dashboard includes:

- **Dashboard**: Market overview and quick analysis
- **Single Stock Analysis**: Comprehensive individual stock analysis
- **Multi-Stock Comparison**: Compare multiple stocks side-by-side
- **Cryptocurrency Analysis**: Analyze crypto markets
- **Trading Signals**: Generate AI-powered trading signals
- **Portfolio Analysis**: Portfolio management and analysis
- **AI Chatbot**: Interactive AI assistant for market analysis
- **Settings**: Configure data sources and API keys
- **About**: Project information and documentation

### AI Chatbot Setup

Add an intelligent AI assistant to your market analysis:

1. **Get free Gemini API key** from [Google AI Studio](https://makersuite.google.com/app/apikey)

2. **Install chatbot packages**:
   ```bash
   python install_chatbot.py
   ```

3. **Add API key** to `api_keys.py`:
   ```python
   'gemini': 'your_actual_gemini_api_key_here',
   ```

4. **Launch dashboard** and navigate to "AI Chatbot" page

**Chatbot Features:**
- Stock analysis: "Analyze Apple stock"
- Market trends: "What's the tech sector outlook?"
- Technical indicators: "Explain RSI indicator"
- Investment advice: "Should I buy Tesla?"
- Risk assessment: "What are crypto risks?"

### Command Line Usage

1. **Analyze a single stock**
   ```bash
   python main_analysis.py --symbol AAPL --period 1y
   ```

2. **Analyze multiple stocks**
   ```bash
   python main_analysis.py --symbols AAPL MSFT GOOGL AMZN --period 6mo
   ```

3. **Analyze cryptocurrency market**
   ```bash
   python main_analysis.py --crypto --period 1y
   ```

4. **Generate trading signals**
   ```bash
   python main_analysis.py --signals AAPL --period 6mo
   ```

5. **Portfolio analysis**
   ```bash
   python main_analysis.py --portfolio AAPL MSFT GOOGL AMZN TSLA --period 1y
   ```

### Python API Usage

```python
from data_loader import DataLoader
from visualization import MarketVisualizer
from ml_models import MarketPredictor

# Initialize components
loader = DataLoader()
visualizer = MarketVisualizer()
predictor = MarketPredictor()

# Load data
data = loader.load_stock_data('AAPL', period='1y')

# Create visualizations
visualizer.plot_price_chart(data, 'AAPL')
visualizer.plot_technical_indicators(data, 'AAPL')

# Train ML models
X, y, features = predictor.prepare_features(data)
results = predictor.train_traditional_models(X, y)

# Predict future prices
future_prices = predictor.predict_future_prices(data.tail(100), 'Random Forest', days_ahead=30)
```

## Technical Indicators

The project includes comprehensive technical analysis indicators:

- **Moving Averages**: SMA (5, 10, 20, 50, 100, 200), EMA (12, 26, 50)
- **MACD**: Moving Average Convergence Divergence
- **RSI**: Relative Strength Index
- **Bollinger Bands**: Price volatility bands
- **Volume Indicators**: Volume SMA, Volume ratio
- **Custom Indicators**: Price change, volatility, high-low ratio

## Machine Learning Models

### Traditional Models
- **Linear Regression**: Baseline model
- **Ridge/Lasso Regression**: Regularized linear models
- **Random Forest**: Ensemble method with feature importance
- **Gradient Boosting**: Advanced ensemble method
- **XGBoost**: Optimized gradient boosting
- **LightGBM**: Fast gradient boosting
- **Support Vector Regression**: Non-linear regression
- **Neural Networks**: Multi-layer perceptron

### Deep Learning Models
- **LSTM**: Long Short-Term Memory for time series
- **GRU**: Gated Recurrent Unit
- **CNN-LSTM**: Convolutional + LSTM hybrid

## Visualization Features

- **Price Charts**: Candlestick, line, OHLC charts
- **Technical Indicators**: Multi-panel technical analysis
- **Correlation Heatmaps**: Stock correlation analysis
- **Returns Distribution**: Statistical analysis of returns
- **Interactive Charts**: Plotly-based interactive visualizations
- **Sector Performance**: Comparative sector analysis
- **Prediction Charts**: Historical data with ML predictions

## Configuration

The `config.py` file contains all project settings:

- **Data Sources**: API keys and rate limits
- **Technical Indicators**: Periods and parameters
- **ML Models**: Model parameters and hyperparameters
- **Visualization**: Chart styles and colors
- **File Paths**: Directory configurations
- **Risk Management**: Trading parameters

## 🔧 API Key Setup

### Yahoo Finance (No API key required)
```python
# Already configured in data_loader.py
data = loader.load_stock_data('AAPL')
```

### Alpha Vantage
1. Get free API key from https://www.alphavantage.co/support/#api-key
2. Update `config.py`:
   ```python
   DATA_SOURCES['alpha_vantage']['api_key'] = 'YOUR_API_KEY'
   DATA_SOURCES['alpha_vantage']['enabled'] = True
   ```

### Quandl
1. Get free API key from https://www.quandl.com/account/api
2. Update `config.py`:
   ```python
   DATA_SOURCES['quandl']['api_key'] = 'YOUR_API_KEY'
   DATA_SOURCES['quandl']['enabled'] = True
   ```

## 📝 Example Outputs

### Analysis Results
```json
{
  "symbol": "AAPL",
  "current_price": 150.25,
  "price_change_pct": 2.5,
  "volatility": 25.3,
  "model_performance": {
    "Random Forest": {"rmse": 1.25, "r2": 0.85},
    "XGBoost": {"rmse": 1.18, "r2": 0.87}
  },
  "future_predictions": [151.2, 152.1, 153.0, 154.2, 155.1]
}
```

### Trading Signals
```json
{
  "symbol": "AAPL",
  "overall_signal": "BUY",
  "current_price": 150.25,
  "predicted_price_5d": 155.1,
  "confidence": 0.032,
  "technical_signals": {
    "rsi_signal": "BUY",
    "macd_signal": "BUY",
    "trend_signal": "BUY"
  }
}
```

## Use Cases

1. **Individual Investors**: Analyze stocks and generate trading signals
2. **Portfolio Managers**: Comprehensive portfolio analysis and risk assessment
3. **Quantitative Analysts**: Backtest strategies and develop new models
4. **Researchers**: Academic research on market behavior and ML applications
5. **Students**: Learn about financial analysis and machine learning

## Advanced Features

### Custom Indicators
Add your own technical indicators by extending the `DataLoader` class:

```python
def custom_indicator(self, data):
    # Your custom calculation
    return calculated_values
```

### Model Customization
Modify ML models by updating the `MarketPredictor` class:

```python
def custom_model(self, X, y):
    # Your custom model implementation
    return trained_model
```

### Data Export
Export analysis results in multiple formats:

```python
# Save as CSV
data.to_csv('analysis_results.csv')

# Save as JSON
results.to_json('analysis_results.json')

# Save as Parquet
data.to_parquet('analysis_results.parquet')
```

## 🚨 Risk Disclaimer

**IMPORTANT**: This project is for educational and research purposes only. It should not be used as the sole basis for investment decisions. Always:

- Consult with financial advisors
- Conduct your own research
- Understand the risks involved
- Never invest more than you can afford to lose
- Past performance does not guarantee future results

## 🤝 Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For questions, issues, or contributions:

- Create an issue on GitHub
- Contact the maintainers
- Check the documentation

## 🔄 Updates and Roadmap

### Planned Features
- [ ] Real-time data streaming
- [ ] Options analysis
- [ ] Sentiment analysis integration
- [ ] Web dashboard
- [ ] Mobile app
- [ ] Cloud deployment
- [ ] Advanced backtesting
- [ ] Risk management tools

### Recent Updates
- Initial project setup
- Core ML models implementation
- Visualization tools
- Configuration system
- Comprehensive documentation

---

**Happy Trading!**
