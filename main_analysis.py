#!/usr/bin/env python3
"""
DHAN-ANUMAAN - AI Market Trend Analysis - Main Analysis Script

This script provides a comprehensive market trend analysis using various
machine learning models and technical indicators.

Author: AI Assistant
Date: 2024
"""

import os
import sys
import argparse
import logging
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data_loader import DataLoader
from visualization import MarketVisualizer
from ml_models import MarketPredictor
import config

# Set up logging
def setup_logging():
    """Set up logging configuration"""
    log_dir = config.PATHS['logs_directory']
    os.makedirs(log_dir, exist_ok=True)
    
    logging.basicConfig(
        level=getattr(logging, config.LOGGING['level']),
        format=config.LOGGING['format'],
        handlers=[
            logging.FileHandler(config.LOGGING['file']),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger(__name__)

class MarketTrendAnalyzer:
    """
    Main class for comprehensive market trend analysis
    """
    
    def __init__(self):
        self.logger = setup_logging()
        self.data_loader = DataLoader()
        self.visualizer = MarketVisualizer()
        self.predictor = MarketPredictor()
        
        # Create necessary directories
        self._create_directories()
        
    def _create_directories(self):
        """Create necessary directories for the project"""
        directories = [
            config.PATHS['data_directory'],
            config.PATHS['models_directory'],
            config.PATHS['charts_directory'],
            config.PATHS['results_directory'],
            config.PATHS['logs_directory']
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            self.logger.info(f"Created directory: {directory}")
    
    def analyze_single_stock(self, symbol, period='1y', save_results=True):
        """
        Perform comprehensive analysis on a single stock
        
        Args:
            symbol (str): Stock symbol
            period (str): Time period for analysis
            save_results (bool): Whether to save results
        
        Returns:
            dict: Analysis results
        """
        self.logger.info(f"Starting analysis for {symbol}")
        
        try:
            # Load data
            self.logger.info(f"Loading data for {symbol}")
            data = self.data_loader.load_stock_data(symbol, period=period)
            
            if data is None or data.empty:
                self.logger.error(f"No data available for {symbol}")
                return None
            
            self.logger.info(f"Loaded {len(data)} data points for {symbol}")
            
            # Prepare features for ML models
            X, y, feature_columns = self.predictor.prepare_features(data)
            
            # Train models
            self.logger.info("Training traditional ML models...")
            traditional_results = self.predictor.train_traditional_models(X, y)
            
            self.logger.info("Training LSTM model...")
            lstm_results = self.predictor.train_lstm_model(X, y)
            
            # Create visualizations
            self.logger.info("Creating visualizations...")
            chart_path = f"{config.PATHS['charts_directory']}/{symbol}_analysis.png"
            
            self.visualizer.plot_price_chart(data, symbol, chart_type='line', 
                                           save_path=chart_path)
            
            indicators_path = f"{config.PATHS['charts_directory']}/{symbol}_indicators.png"
            self.visualizer.plot_technical_indicators(data, symbol, 
                                                    save_path=indicators_path)
            
            returns_path = f"{config.PATHS['charts_directory']}/{symbol}_returns.png"
            self.visualizer.plot_returns_distribution(data, symbol, 
                                                    save_path=returns_path)
            
            # Get feature importance
            importance_df = self.predictor.get_feature_importance('Random Forest', 
                                                                feature_columns)
            
            # Predict future prices
            future_prices = self.predictor.predict_future_prices(
                data.tail(100), 'Random Forest', days_ahead=30
            )
            
            # Compile results
            results = {
                'symbol': symbol,
                'analysis_date': datetime.now().isoformat(),
                'data_points': len(data),
                'period': period,
                'model_performance': traditional_results,
                'lstm_performance': lstm_results,
                'feature_importance': importance_df.to_dict() if importance_df is not None else None,
                'future_predictions': future_prices.tolist() if future_prices is not None else None,
                'current_price': data['close'].iloc[-1],
                'price_change_pct': ((data['close'].iloc[-1] - data['close'].iloc[-2]) / data['close'].iloc[-2]) * 100,
                'volatility': data['close'].pct_change().std() * np.sqrt(252) * 100,
                'charts_created': [chart_path, indicators_path, returns_path]
            }
            
            # Save results
            if save_results:
                results_path = f"{config.PATHS['results_directory']}/{symbol}_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                pd.Series(results).to_json(results_path)
                self.logger.info(f"Results saved to {results_path}")
            
            self.logger.info(f"Analysis completed for {symbol}")
            return results
            
        except Exception as e:
            self.logger.error(f"Error analyzing {symbol}: {str(e)}")
            return None
    
    def analyze_multiple_stocks(self, symbols, period='1y', save_results=True):
        """
        Analyze multiple stocks and compare their performance
        
        Args:
            symbols (list): List of stock symbols
            period (str): Time period for analysis
            save_results (bool): Whether to save results
        
        Returns:
            dict: Comparative analysis results
        """
        self.logger.info(f"Starting multi-stock analysis for {len(symbols)} stocks")
        
        results = {}
        data_dict = {}
        
        # Load data for all stocks
        for symbol in symbols:
            self.logger.info(f"Loading data for {symbol}")
            data = self.data_loader.load_stock_data(symbol, period=period)
            if data is not None:
                data_dict[symbol] = data
                results[symbol] = self.analyze_single_stock(symbol, period, save_results=False)
        
        # Create comparative visualizations
        if len(data_dict) > 1:
            correlation_path = f"{config.PATHS['charts_directory']}/correlation_heatmap.png"
            self.visualizer.plot_correlation_heatmap(data_dict, save_path=correlation_path)
        
        # Calculate sector performance
        sector_performance = {}
        for symbol, result in results.items():
            if result is not None:
                sector_performance[symbol] = result['price_change_pct']
        
        if sector_performance:
            sector_path = f"{config.PATHS['charts_directory']}/sector_performance.png"
            self.visualizer.plot_sector_performance(sector_performance, save_path=sector_path)
        
        # Compile comparative results
        comparative_results = {
            'analysis_date': datetime.now().isoformat(),
            'symbols_analyzed': list(results.keys()),
            'individual_results': results,
            'sector_performance': sector_performance,
            'correlation_chart': correlation_path if len(data_dict) > 1 else None,
            'sector_chart': sector_path if sector_performance else None
        }
        
        if save_results:
            results_path = f"{config.PATHS['results_directory']}/multi_stock_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            pd.Series(comparative_results).to_json(results_path)
            self.logger.info(f"Comparative results saved to {results_path}")
        
        return comparative_results
    
    def analyze_crypto_market(self, symbols=None, period='1y'):
        """
        Analyze cryptocurrency market trends
        
        Args:
            symbols (list): List of crypto symbols
            period (str): Time period for analysis
        
        Returns:
            dict: Crypto analysis results
        """
        if symbols is None:
            symbols = config.STOCK_SYMBOLS['crypto']
        
        self.logger.info(f"Starting crypto market analysis for {len(symbols)} cryptocurrencies")
        
        return self.analyze_multiple_stocks(symbols, period)
    
    def generate_trading_signals(self, symbol, period='6mo'):
        """
        Generate trading signals based on technical analysis and ML predictions
        
        Args:
            symbol (str): Stock symbol
            period (str): Time period for analysis
        
        Returns:
            dict: Trading signals and recommendations
        """
        self.logger.info(f"Generating trading signals for {symbol}")
        
        # Load data
        data = self.data_loader.load_stock_data(symbol, period=period)
        if data is None:
            return None
        
        # Prepare features and train models
        X, y, feature_columns = self.predictor.prepare_features(data)
        self.predictor.train_traditional_models(X, y)
        
        # Get current technical indicators
        current_data = data.tail(1)
        current_rsi = current_data['rsi'].iloc[0]
        current_macd = current_data['macd'].iloc[0]
        current_macd_signal = current_data['macd_signal'].iloc[0]
        current_price = current_data['close'].iloc[0]
        
        # Generate signals based on technical indicators
        signals = {
            'rsi_signal': 'BUY' if current_rsi < 30 else 'SELL' if current_rsi > 70 else 'HOLD',
            'macd_signal': 'BUY' if current_macd > current_macd_signal else 'SELL',
            'trend_signal': 'BUY' if current_data['sma_20'].iloc[0] > current_data['sma_50'].iloc[0] else 'SELL'
        }
        
        # Get ML prediction
        future_prices = self.predictor.predict_future_prices(data.tail(100), 'Random Forest', days_ahead=5)
        ml_signal = 'BUY' if future_prices[0] > current_price else 'SELL' if future_prices[0] < current_price else 'HOLD'
        
        # Calculate overall signal strength
        buy_signals = sum(1 for signal in signals.values() if signal == 'BUY')
        sell_signals = sum(1 for signal in signals.values() if signal == 'SELL')
        
        overall_signal = 'STRONG BUY' if buy_signals >= 3 else 'BUY' if buy_signals >= 2 else \
                        'STRONG SELL' if sell_signals >= 3 else 'SELL' if sell_signals >= 2 else 'HOLD'
        
        trading_signals = {
            'symbol': symbol,
            'current_price': current_price,
            'technical_signals': signals,
            'ml_signal': ml_signal,
            'overall_signal': overall_signal,
            'signal_strength': max(buy_signals, sell_signals) / len(signals),
            'predicted_price_5d': future_prices[0] if future_prices is not None else None,
            'confidence': abs(future_prices[0] - current_price) / current_price if future_prices is not None else 0,
            'analysis_date': datetime.now().isoformat()
        }
        
        return trading_signals
    
    def run_portfolio_analysis(self, portfolio_symbols, period='1y'):
        """
        Run comprehensive portfolio analysis
        
        Args:
            portfolio_symbols (list): List of symbols in portfolio
            period (str): Time period for analysis
        
        Returns:
            dict: Portfolio analysis results
        """
        self.logger.info(f"Running portfolio analysis for {len(portfolio_symbols)} stocks")
        
        # Analyze each stock in portfolio
        portfolio_results = {}
        total_return = 0
        
        for symbol in portfolio_symbols:
            result = self.analyze_single_stock(symbol, period, save_results=False)
            if result is not None:
                portfolio_results[symbol] = result
                total_return += result['price_change_pct']
        
        # Calculate portfolio metrics
        portfolio_metrics = {
            'total_return': total_return,
            'average_return': total_return / len(portfolio_symbols),
            'volatility': np.mean([r['volatility'] for r in portfolio_results.values()]),
            'best_performer': max(portfolio_results.items(), key=lambda x: x[1]['price_change_pct']),
            'worst_performer': min(portfolio_results.items(), key=lambda x: x[1]['price_change_pct']),
            'analysis_date': datetime.now().isoformat()
        }
        
        return {
            'portfolio_symbols': portfolio_symbols,
            'individual_results': portfolio_results,
            'portfolio_metrics': portfolio_metrics
        }

def main():
    """Main function to run the market trend analysis"""
    parser = argparse.ArgumentParser(description='AI Market Trend Analysis')
    parser.add_argument('--symbol', type=str, help='Single stock symbol to analyze')
    parser.add_argument('--symbols', nargs='+', help='Multiple stock symbols to analyze')
    parser.add_argument('--crypto', action='store_true', help='Analyze cryptocurrency market')
    parser.add_argument('--portfolio', nargs='+', help='Analyze portfolio of stocks')
    parser.add_argument('--period', type=str, default='1y', help='Time period for analysis')
    parser.add_argument('--signals', type=str, help='Generate trading signals for symbol')
    parser.add_argument('--save', action='store_true', default=True, help='Save results')
    
    args = parser.parse_args()
    
    # Initialize analyzer
    analyzer = MarketTrendAnalyzer()
    
    if args.symbol:
        # Single stock analysis
        print(f"Analyzing {args.symbol}...")
        results = analyzer.analyze_single_stock(args.symbol, args.period, args.save)
        if results:
            print(f"\nAnalysis completed for {args.symbol}")
            print(f"Current Price: ${results['current_price']:.2f}")
            print(f"Price Change: {results['price_change_pct']:.2f}%")
            print(f"Volatility: {results['volatility']:.2f}%")
    
    elif args.symbols:
        # Multiple stocks analysis
        print(f"Analyzing {len(args.symbols)} stocks...")
        results = analyzer.analyze_multiple_stocks(args.symbols, args.period, args.save)
        if results:
            print(f"\nMulti-stock analysis completed")
            print(f"Symbols analyzed: {results['symbols_analyzed']}")
    
    elif args.crypto:
        # Crypto analysis
        print("Analyzing cryptocurrency market...")
        results = analyzer.analyze_crypto_market(period=args.period)
        if results:
            print(f"\nCrypto analysis completed")
    
    elif args.portfolio:
        # Portfolio analysis
        print(f"Analyzing portfolio with {len(args.portfolio)} stocks...")
        results = analyzer.run_portfolio_analysis(args.portfolio, args.period)
        if results:
            print(f"\nPortfolio analysis completed")
            print(f"Total Return: {results['portfolio_metrics']['total_return']:.2f}%")
            print(f"Average Return: {results['portfolio_metrics']['average_return']:.2f}%")
    
    elif args.signals:
        # Trading signals
        print(f"Generating trading signals for {args.signals}...")
        signals = analyzer.generate_trading_signals(args.signals, args.period)
        if signals:
            print(f"\nTrading signals for {args.signals}:")
            print(f"Overall Signal: {signals['overall_signal']}")
            print(f"Current Price: ${signals['current_price']:.2f}")
            print(f"Predicted Price (5d): ${signals['predicted_price_5d']:.2f}")
            print(f"Confidence: {signals['confidence']:.2%}")
    
    else:
        # Default: Analyze tech stocks
        print("Running default analysis on tech stocks...")
        tech_stocks = config.STOCK_SYMBOLS['tech_stocks'][:5]  # Analyze first 5 tech stocks
        results = analyzer.analyze_multiple_stocks(tech_stocks, args.period, args.save)
        if results:
            print(f"\nDefault analysis completed for tech stocks")

if __name__ == "__main__":
    main()
