import os
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class DataLoader:
    """
    A comprehensive data loader for market trend analysis
    Supports multiple data sources and formats
    """
    
    def __init__(self, config=None):
        self.config = config or {}
        self.data_cache = {}
        
    def load_stock_data(self, symbol, period="1y", interval="1d", source="yfinance"):
        """
        Load stock data from various sources
        
        Args:
            symbol (str): Stock symbol (e.g., 'AAPL', 'MSFT')
            period (str): Time period ('1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max')
            interval (str): Data interval ('1m', '2m', '5m', '15m', '30m', '60m', '90m', '1h', '1d', '5d', '1wk', '1mo', '3mo')
            source (str): Data source ('yfinance', 'alpha_vantage')
        
        Returns:
            pd.DataFrame: Stock data with OHLCV columns
        """
        try:
            if source == "yfinance":
                ticker = yf.Ticker(symbol)
                data = ticker.history(period=period, interval=interval)
                
                if data.empty:
                    raise ValueError(f"No data found for symbol: {symbol}")
                
                # Standardize column names
                data.columns = data.columns.str.lower()
                data = data.rename(columns={
                    'adj close': 'adj_close'
                })
                
                # Add technical indicators
                data = self._add_technical_indicators(data)
                
                return data
                
            elif source == "alpha_vantage":
                # Implementation for Alpha Vantage API
                return self._load_alpha_vantage_data(symbol, period, interval)
                
        except Exception as e:
            print(f"Error loading data for {symbol}: {str(e)}")
            return None
    
    def load_multiple_stocks(self, symbols, period="1y", interval="1d"):
        """
        Load data for multiple stocks
        
        Args:
            symbols (list): List of stock symbols
            period (str): Time period
            interval (str): Data interval
        
        Returns:
            dict: Dictionary with symbol as key and DataFrame as value
        """
        data_dict = {}
        
        for symbol in symbols:
            print(f"Loading data for {symbol}...")
            data = self.load_stock_data(symbol, period, interval)
            if data is not None:
                data_dict[symbol] = data
        
        return data_dict
    
    def load_crypto_data(self, symbol, period="1y", interval="1d"):
        """
        Load cryptocurrency data
        
        Args:
            symbol (str): Crypto symbol (e.g., 'BTC-USD', 'ETH-USD')
            period (str): Time period
            interval (str): Data interval
        
        Returns:
            pd.DataFrame: Crypto data
        """
        return self.load_stock_data(symbol, period, interval)
    
    def load_economic_indicators(self):
        """
        Load economic indicators (GDP, inflation, etc.)
        """
        # This would typically connect to FRED API or similar
        # For now, return a placeholder
        print("Economic indicators loading not implemented yet")
        return None
    
    def _add_technical_indicators(self, data):
        """
        Add technical indicators to the data
        
        Args:
            data (pd.DataFrame): OHLCV data
        
        Returns:
            pd.DataFrame: Data with technical indicators
        """
        # Moving Averages
        data['sma_20'] = data['close'].rolling(window=20).mean()
        data['sma_50'] = data['close'].rolling(window=50).mean()
        data['ema_12'] = data['close'].ewm(span=12).mean()
        data['ema_26'] = data['close'].ewm(span=26).mean()
        
        # MACD
        data['macd'] = data['ema_12'] - data['ema_26']
        data['macd_signal'] = data['macd'].ewm(span=9).mean()
        data['macd_histogram'] = data['macd'] - data['macd_signal']
        
        # RSI
        data['rsi'] = self._calculate_rsi(data['close'])
        
        # Bollinger Bands
        data['bb_middle'] = data['close'].rolling(window=20).mean()
        bb_std = data['close'].rolling(window=20).std()
        data['bb_upper'] = data['bb_middle'] + (bb_std * 2)
        data['bb_lower'] = data['bb_middle'] - (bb_std * 2)
        
        # Volume indicators
        data['volume_sma'] = data['volume'].rolling(window=20).mean()
        data['volume_ratio'] = data['volume'] / data['volume_sma']
        
        return data
    
    def _calculate_rsi(self, prices, period=14):
        """
        Calculate Relative Strength Index (RSI)
        
        Args:
            prices (pd.Series): Price series
            period (int): RSI period
        
        Returns:
            pd.Series: RSI values
        """
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def _load_alpha_vantage_data(self, symbol, period, interval):
        """
        Load data from Alpha Vantage API
        """
        # Placeholder for Alpha Vantage implementation
        print("Alpha Vantage integration not implemented yet")
        return None
    
    def save_data(self, data, filename, format='csv'):
        """
        Save data to file
        
        Args:
            data (pd.DataFrame): Data to save
            filename (str): Output filename
            format (str): File format ('csv', 'parquet', 'json')
        """
        try:
            if format == 'csv':
                data.to_csv(filename)
            elif format == 'parquet':
                data.to_parquet(filename)
            elif format == 'json':
                data.to_json(filename)
            print(f"Data saved to {filename}")
        except Exception as e:
            print(f"Error saving data: {str(e)}")
    
    def load_from_file(self, filename, format='csv'):
        """
        Load data from file
        
        Args:
            filename (str): Input filename
            format (str): File format ('csv', 'parquet', 'json')
        
        Returns:
            pd.DataFrame: Loaded data
        """
        try:
            if format == 'csv':
                return pd.read_csv(filename, index_col=0, parse_dates=True)
            elif format == 'parquet':
                return pd.read_parquet(filename)
            elif format == 'json':
                return pd.read_json(filename)
        except Exception as e:
            print(f"Error loading data from {filename}: {str(e)}")
            return None

# Example usage
if __name__ == "__main__":
    # Initialize data loader
    loader = DataLoader()
    
    # Load sample stock data
    print("Loading Apple stock data...")
    aapl_data = loader.load_stock_data('AAPL', period='6mo')
    
    if aapl_data is not None:
        print(f"Loaded {len(aapl_data)} rows of data")
        print("\nFirst few rows:")
        print(aapl_data.head())
        
        print("\nData columns:")
        print(aapl_data.columns.tolist())
        
        # Save sample data
        loader.save_data(aapl_data, 'sample_aapl_data.csv')
