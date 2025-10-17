import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import mplfinance as mpf
import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class MarketVisualizer:
    """
    Comprehensive visualization tools for market trend analysis
    """
    
    def __init__(self, figsize=(12, 8)):
        self.figsize = figsize
        self.colors = {
            'bullish': '#2E8B57',  # Sea Green
            'bearish': '#DC143C',  # Crimson
            'neutral': '#4682B4',  # Steel Blue
            'volume': '#87CEEB',  # Sky Blue
            'trend': '#FF6347'     # Tomato
        }
    
    def plot_price_chart(self, data, symbol, chart_type='candlestick', save_path=None):
        """
        Create price charts with various styles
        
        Args:
            data (pd.DataFrame): OHLCV data
            symbol (str): Stock symbol
            chart_type (str): 'candlestick', 'line', 'ohlc'
            save_path (str): Path to save the chart
        """
        if chart_type == 'candlestick':
            fig, ax = plt.subplots(figsize=self.figsize)
            
            # Create candlestick chart
            mpf.plot(data, type='candle', style='charles', 
                    title=f'{symbol} Price Chart',
                    volume=True, ax=ax)
            
        elif chart_type == 'line':
            fig, ax = plt.subplots(figsize=self.figsize)
            
            ax.plot(data.index, data['close'], linewidth=2, 
                   color=self.colors['trend'], label='Close Price')
            ax.plot(data.index, data['sma_20'], alpha=0.7, 
                   label='SMA 20', color='orange')
            ax.plot(data.index, data['sma_50'], alpha=0.7, 
                   label='SMA 50', color='purple')
            
            ax.set_title(f'{symbol} Price Chart with Moving Averages', fontsize=16)
            ax.set_xlabel('Date', fontsize=12)
            ax.set_ylabel('Price ($)', fontsize=12)
            ax.legend()
            ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_technical_indicators(self, data, symbol, save_path=None):
        """
        Plot technical indicators
        
        Args:
            data (pd.DataFrame): Data with technical indicators
            symbol (str): Stock symbol
            save_path (str): Path to save the chart
        """
        fig, axes = plt.subplots(4, 1, figsize=(15, 12))
        
        # Price and Moving Averages
        axes[0].plot(data.index, data['close'], label='Close', linewidth=2)
        axes[0].plot(data.index, data['sma_20'], label='SMA 20', alpha=0.7)
        axes[0].plot(data.index, data['sma_50'], label='SMA 50', alpha=0.7)
        axes[0].fill_between(data.index, data['bb_lower'], data['bb_upper'], 
                            alpha=0.2, label='Bollinger Bands')
        axes[0].set_title(f'{symbol} - Price and Moving Averages')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        # MACD
        axes[1].plot(data.index, data['macd'], label='MACD', color='blue')
        axes[1].plot(data.index, data['macd_signal'], label='Signal', color='red')
        axes[1].bar(data.index, data['macd_histogram'], label='Histogram', alpha=0.6)
        axes[1].set_title('MACD')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        
        # RSI
        axes[2].plot(data.index, data['rsi'], label='RSI', color='purple')
        axes[2].axhline(y=70, color='r', linestyle='--', alpha=0.7, label='Overbought')
        axes[2].axhline(y=30, color='g', linestyle='--', alpha=0.7, label='Oversold')
        axes[2].axhline(y=50, color='k', linestyle='-', alpha=0.3)
        axes[2].set_title('RSI (Relative Strength Index)')
        axes[2].set_ylabel('RSI')
        axes[2].legend()
        axes[2].grid(True, alpha=0.3)
        
        # Volume
        axes[3].bar(data.index, data['volume'], alpha=0.6, color=self.colors['volume'])
        axes[3].plot(data.index, data['volume_sma'], color='red', linewidth=2, label='Volume SMA')
        axes[3].set_title('Volume')
        axes[3].set_ylabel('Volume')
        axes[3].legend()
        axes[3].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_correlation_heatmap(self, data_dict, save_path=None):
        """
        Plot correlation heatmap for multiple stocks
        
        Args:
            data_dict (dict): Dictionary with symbol as key and DataFrame as value
            save_path (str): Path to save the chart
        """
        # Extract close prices for all symbols
        close_prices = pd.DataFrame()
        
        for symbol, data in data_dict.items():
            close_prices[symbol] = data['close']
        
        # Calculate correlation matrix
        correlation_matrix = close_prices.corr()
        
        # Create heatmap
        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=0.5)
        plt.title('Stock Price Correlation Matrix', fontsize=16)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_returns_distribution(self, data, symbol, save_path=None):
        """
        Plot returns distribution
        
        Args:
            data (pd.DataFrame): Price data
            symbol (str): Stock symbol
            save_path (str): Path to save the chart
        """
        # Calculate returns
        returns = data['close'].pct_change().dropna()
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Returns time series
        axes[0, 0].plot(returns.index, returns, alpha=0.7)
        axes[0, 0].set_title(f'{symbol} - Daily Returns')
        axes[0, 0].set_ylabel('Returns')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Returns histogram
        axes[0, 1].hist(returns, bins=50, alpha=0.7, color=self.colors['neutral'])
        axes[0, 1].set_title(f'{symbol} - Returns Distribution')
        axes[0, 1].set_xlabel('Returns')
        axes[0, 1].set_ylabel('Frequency')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Q-Q plot
        from scipy import stats
        stats.probplot(returns, dist="norm", plot=axes[1, 0])
        axes[1, 0].set_title(f'{symbol} - Q-Q Plot')
        axes[1, 0].grid(True, alpha=0.3)
        
        # Rolling volatility
        rolling_vol = returns.rolling(window=30).std() * np.sqrt(252)
        axes[1, 1].plot(rolling_vol.index, rolling_vol, color=self.colors['trend'])
        axes[1, 1].set_title(f'{symbol} - Rolling Volatility (30-day)')
        axes[1, 1].set_ylabel('Volatility')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_interactive_chart(self, data, symbol):
        """
        Create interactive Plotly chart
        
        Args:
            data (pd.DataFrame): OHLCV data
            symbol (str): Stock symbol
        """
        fig = make_subplots(
            rows=3, cols=1,
            shared_xaxes=True,
            vertical_spacing=0.03,
            subplot_titles=(f'{symbol} Price', 'Volume', 'RSI'),
            row_width=[0.2, 0.1, 0.1]
        )
        
        # Candlestick chart
        fig.add_trace(
            go.Candlestick(
                x=data.index,
                open=data['open'],
                high=data['high'],
                low=data['low'],
                close=data['close'],
                name=symbol
            ),
            row=1, col=1
        )
        
        # Moving averages
        fig.add_trace(
            go.Scatter(x=data.index, y=data['sma_20'], name='SMA 20'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(x=data.index, y=data['sma_50'], name='SMA 50'),
            row=1, col=1
        )
        
        # Volume
        fig.add_trace(
            go.Bar(x=data.index, y=data['volume'], name='Volume'),
            row=2, col=1
        )
        
        # RSI
        fig.add_trace(
            go.Scatter(x=data.index, y=data['rsi'], name='RSI'),
            row=3, col=1
        )
        
        # Add RSI levels
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=3, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=3, col=1)
        
        fig.update_layout(
            title=f'{symbol} Interactive Chart',
            xaxis_rangeslider_visible=False,
            height=800
        )
        
        fig.show()
    
    def plot_sector_performance(self, sector_data, save_path=None):
        """
        Plot sector performance comparison
        
        Args:
            sector_data (dict): Dictionary with sector names and performance data
            save_path (str): Path to save the chart
        """
        sectors = list(sector_data.keys())
        performance = list(sector_data.values())
        
        colors = ['green' if p > 0 else 'red' for p in performance]
        
        plt.figure(figsize=(12, 6))
        bars = plt.bar(sectors, performance, color=colors, alpha=0.7)
        
        # Add value labels on bars
        for bar, value in zip(bars, performance):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    f'{value:.2f}%', ha='center', va='bottom')
        
        plt.title('Sector Performance Comparison', fontsize=16)
        plt.xlabel('Sectors', fontsize=12)
        plt.ylabel('Performance (%)', fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def plot_prediction_chart(self, historical_data, predictions, symbol, save_path=None):
        """
        Plot historical data with predictions
        
        Args:
            historical_data (pd.DataFrame): Historical price data
            predictions (np.array): Predicted prices
            symbol (str): Stock symbol
            save_path (str): Path to save the chart
        """
        plt.figure(figsize=(15, 8))
        
        # Plot historical data
        plt.plot(historical_data.index, historical_data['close'], 
                label='Historical Price', color='blue', linewidth=2)
        
        # Plot predictions
        future_dates = pd.date_range(start=historical_data.index[-1], 
                                   periods=len(predictions)+1, freq='D')[1:]
        plt.plot(future_dates, predictions, 
                label='Predictions', color='red', linewidth=2, linestyle='--')
        
        plt.title(f'{symbol} - Price Prediction', fontsize=16)
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Price ($)', fontsize=12)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()

# Example usage
if __name__ == "__main__":
    # Initialize visualizer
    visualizer = MarketVisualizer()
    
    # Example: Load some sample data and create visualizations
    from data_loader import DataLoader
    
    loader = DataLoader()
    data = loader.load_stock_data('AAPL', period='3mo')
    
    if data is not None:
        # Create various visualizations
        visualizer.plot_price_chart(data, 'AAPL', chart_type='line')
        visualizer.plot_technical_indicators(data, 'AAPL')
        visualizer.plot_returns_distribution(data, 'AAPL')
        visualizer.plot_interactive_chart(data, 'AAPL')
