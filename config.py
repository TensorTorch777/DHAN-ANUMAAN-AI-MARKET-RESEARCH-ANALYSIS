# Configuration file for AI Market Trend Analysis Project

# Import API keys
try:
    from api_keys import get_api_key, is_api_key_configured
except ImportError:
    # Fallback if api_keys.py doesn't exist
    def get_api_key(service):
        return None
    def is_api_key_configured(service):
        return False

# Data Sources Configuration
DATA_SOURCES = {
    'yfinance': {
        'enabled': True,
        'rate_limit': 2000,  # requests per hour
        'timeout': 30
    },
    'alpha_vantage': {
        'enabled': is_api_key_configured('alpha_vantage'),
        'api_key': get_api_key('alpha_vantage'),
        'rate_limit': 5,  # requests per minute for free tier
        'timeout': 30
    },
    'quandl': {
        'enabled': is_api_key_configured('quandl'),
        'api_key': get_api_key('quandl'),
        'rate_limit': 50,  # requests per day for free tier
        'timeout': 30
    },
    'fred': {
        'enabled': is_api_key_configured('fred'),
        'api_key': get_api_key('fred'),
        'rate_limit': 120,  # requests per minute
        'timeout': 30
    },
    'iex_cloud': {
        'enabled': is_api_key_configured('iex_cloud'),
        'api_key': get_api_key('iex_cloud'),
        'rate_limit': 100,  # requests per second for paid plans
        'timeout': 30
    },
    'polygon': {
        'enabled': is_api_key_configured('polygon'),
        'api_key': get_api_key('polygon'),
        'rate_limit': 5,  # requests per minute for free tier
        'timeout': 30
    }
}

# Default Data Parameters
DEFAULT_PARAMS = {
    'period': '1y',  # Default period for data fetching
    'interval': '1d',  # Default interval
    'lookback_days': 30,  # Days to look back for features
    'test_size': 0.2,  # Test set size for ML models
    'sequence_length': 60  # Sequence length for LSTM
}

# Stock Symbols Configuration
STOCK_SYMBOLS = {
    'tech_stocks': ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'NVDA', 'NFLX'],
    'finance_stocks': ['JPM', 'BAC', 'WFC', 'GS', 'MS', 'C', 'AXP', 'V'],
    'healthcare_stocks': ['JNJ', 'PFE', 'UNH', 'ABBV', 'MRK', 'TMO', 'ABT', 'DHR'],
    'energy_stocks': ['XOM', 'CVX', 'COP', 'EOG', 'SLB', 'KMI', 'WMB', 'PSX'],
    'crypto': ['BTC-USD', 'ETH-USD', 'ADA-USD', 'SOL-USD', 'DOT-USD', 'MATIC-USD']
}

# Technical Indicators Configuration
TECHNICAL_INDICATORS = {
    'moving_averages': {
        'sma_periods': [5, 10, 20, 50, 100, 200],
        'ema_periods': [12, 26, 50]
    },
    'macd': {
        'fast_period': 12,
        'slow_period': 26,
        'signal_period': 9
    },
    'rsi': {
        'period': 14,
        'overbought': 70,
        'oversold': 30
    },
    'bollinger_bands': {
        'period': 20,
        'std_dev': 2
    },
    'volume_indicators': {
        'volume_sma_period': 20,
        'volume_ratio_threshold': 1.5
    }
}

# Machine Learning Models Configuration
ML_MODELS = {
    'traditional_models': {
        'Linear Regression': {'enabled': True},
        'Ridge Regression': {'enabled': True, 'alpha': 1.0},
        'Lasso Regression': {'enabled': True, 'alpha': 0.1},
        'Random Forest': {'enabled': True, 'n_estimators': 100, 'max_depth': None},
        'Gradient Boosting': {'enabled': True, 'n_estimators': 100, 'learning_rate': 0.1},
        'XGBoost': {'enabled': True, 'n_estimators': 100, 'max_depth': 6},
        'LightGBM': {'enabled': True, 'n_estimators': 100, 'max_depth': 6},
        'SVR': {'enabled': True, 'kernel': 'rbf', 'C': 1.0},
        'Neural Network': {'enabled': True, 'hidden_layers': (100, 50), 'max_iter': 500}
    },
    'lstm_model': {
        'enabled': True,
        'sequence_length': 60,
        'lstm_units': [50, 50],
        'dropout_rate': 0.2,
        'epochs': 50,
        'batch_size': 32,
        'learning_rate': 0.001
    },
    'hyperparameter_optimization': {
        'enabled': True,
        'cv_folds': 5,
        'n_jobs': -1,
        'scoring': 'neg_mean_squared_error'
    }
}

# Visualization Configuration
VISUALIZATION = {
    'figure_size': (12, 8),
    'dpi': 300,
    'style': 'seaborn-v0_8',
    'colors': {
        'bullish': '#2E8B57',
        'bearish': '#DC143C',
        'neutral': '#4682B4',
        'volume': '#87CEEB',
        'trend': '#FF6347'
    },
    'chart_types': ['candlestick', 'line', 'ohlc'],
    'save_charts': True,
    'chart_format': 'png'
}

# File Paths Configuration
PATHS = {
    'data_directory': 'data/',
    'models_directory': 'models/',
    'charts_directory': 'charts/',
    'results_directory': 'results/',
    'logs_directory': 'logs/'
}

# Logging Configuration
LOGGING = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'logs/market_analysis.log',
    'max_size': 10485760,  # 10MB
    'backup_count': 5
}

# Performance Configuration
PERFORMANCE = {
    'parallel_processing': True,
    'n_jobs': -1,  # Use all available cores
    'memory_limit': '4GB',
    'cache_data': True,
    'cache_directory': 'cache/'
}

# Risk Management Configuration
RISK_MANAGEMENT = {
    'max_position_size': 0.1,  # Maximum 10% of portfolio per position
    'stop_loss': 0.05,  # 5% stop loss
    'take_profit': 0.15,  # 15% take profit
    'max_drawdown': 0.20,  # Maximum 20% drawdown
    'volatility_threshold': 0.30  # Maximum 30% annual volatility
}

# Backtesting Configuration
BACKTESTING = {
    'initial_capital': 100000,  # $100,000 initial capital
    'commission': 0.001,  # 0.1% commission per trade
    'slippage': 0.0005,  # 0.05% slippage
    'start_date': '2020-01-01',
    'end_date': '2023-12-31',
    'rebalance_frequency': 'monthly'
}

# Alerts Configuration
ALERTS = {
    'email_alerts': {
        'enabled': False,
        'smtp_server': 'smtp.gmail.com',
        'smtp_port': 587,
        'username': None,
        'password': None,
        'recipients': []
    },
    'webhook_alerts': {
        'enabled': False,
        'webhook_url': None
    },
    'alert_conditions': {
        'price_change_threshold': 0.05,  # 5% price change
        'volume_spike_threshold': 2.0,  # 2x average volume
        'rsi_extreme_threshold': 80,  # RSI above 80 or below 20
        'macd_signal_threshold': 0.01  # MACD signal strength
    }
}

# Database Configuration
DATABASE = {
    'type': 'sqlite',  # 'sqlite', 'postgresql', 'mongodb'
    'sqlite': {
        'path': 'data/market_data.db'
    },
    'postgresql': {
        'host': 'localhost',
        'port': 5432,
        'database': 'market_data',
        'username': None,
        'password': None
    },
    'mongodb': {
        'host': 'localhost',
        'port': 27017,
        'database': 'market_data',
        'collection': 'stock_data'
    }
}

# API Rate Limiting Configuration
RATE_LIMITING = {
    'yfinance': {
        'requests_per_hour': 2000,
        'requests_per_minute': 100
    },
    'alpha_vantage': {
        'requests_per_minute': 5,  # Free tier
        'requests_per_day': 500   # Free tier
    },
    'quandl': {
        'requests_per_day': 50,    # Free tier
        'requests_per_minute': 10
    }
}

# Feature Engineering Configuration
FEATURE_ENGINEERING = {
    'lag_features': {
        'enabled': True,
        'max_lags': 30,
        'columns': ['close', 'volume', 'rsi', 'macd']
    },
    'rolling_features': {
        'enabled': True,
        'windows': [5, 10, 20, 50],
        'statistics': ['mean', 'std', 'min', 'max']
    },
    'technical_features': {
        'enabled': True,
        'indicators': ['sma', 'ema', 'macd', 'rsi', 'bollinger_bands']
    },
    'fundamental_features': {
        'enabled': False,  # Requires additional data sources
        'metrics': ['pe_ratio', 'pb_ratio', 'debt_to_equity', 'roe']
    }
}

# Model Evaluation Configuration
MODEL_EVALUATION = {
    'metrics': ['mse', 'mae', 'rmse', 'r2', 'mape'],
    'cross_validation': {
        'enabled': True,
        'folds': 5,
        'shuffle': False  # Time series data
    },
    'walk_forward_analysis': {
        'enabled': True,
        'train_size': 0.7,
        'test_size': 0.3,
        'step_size': 30  # days
    }
}

# Export Configuration
EXPORT = {
    'formats': ['csv', 'json', 'parquet'],
    'include_metadata': True,
    'compress': True,
    'timestamp_format': '%Y%m%d_%H%M%S'
}
