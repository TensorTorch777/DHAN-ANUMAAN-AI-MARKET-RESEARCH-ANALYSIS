import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.svm import SVR
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import xgboost as xgb
import lightgbm as lgb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
import warnings
warnings.filterwarnings('ignore')

class MarketPredictor:
    """
    Comprehensive machine learning models for market trend prediction
    """
    
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_importance = {}
        
    def prepare_features(self, data, target_column='close', lookback_days=30):
        """
        Prepare features for machine learning models
        
        Args:
            data (pd.DataFrame): Market data with technical indicators
            target_column (str): Target column for prediction
            lookback_days (int): Number of days to look back for features
        
        Returns:
            tuple: (X, y) features and target arrays
        """
        # Create feature columns
        feature_columns = [
            'open', 'high', 'low', 'close', 'volume',
            'sma_20', 'sma_50', 'ema_12', 'ema_26',
            'macd', 'macd_signal', 'macd_histogram',
            'rsi', 'bb_upper', 'bb_lower', 'bb_middle',
            'volume_sma', 'volume_ratio'
        ]
        
        # Calculate additional features
        data['price_change'] = data['close'].pct_change()
        data['high_low_ratio'] = data['high'] / data['low']
        data['volume_price_trend'] = data['volume'] * data['price_change']
        data['volatility'] = data['close'].rolling(window=10).std()
        
        feature_columns.extend(['price_change', 'high_low_ratio', 
                              'volume_price_trend', 'volatility'])
        
        # Create lagged features
        for col in ['close', 'volume', 'rsi', 'macd']:
            for lag in range(1, lookback_days + 1):
                data[f'{col}_lag_{lag}'] = data[col].shift(lag)
                feature_columns.append(f'{col}_lag_{lag}')
        
        # Calculate rolling statistics
        for window in [5, 10, 20]:
            data[f'close_mean_{window}'] = data['close'].rolling(window=window).mean()
            data[f'close_std_{window}'] = data['close'].rolling(window=window).std()
            data[f'volume_mean_{window}'] = data['volume'].rolling(window=window).mean()
            
            feature_columns.extend([
                f'close_mean_{window}', f'close_std_{window}', f'volume_mean_{window}'
            ])
        
        # Remove rows with NaN values
        data_clean = data.dropna()
        
        # Prepare features and target
        X = data_clean[feature_columns].values
        y = data_clean[target_column].values
        
        return X, y, feature_columns
    
    def train_traditional_models(self, X, y, test_size=0.2):
        """
        Train traditional machine learning models
        
        Args:
            X (np.array): Feature matrix
            y (np.array): Target vector
            test_size (float): Test set size
        
        Returns:
            dict: Model performance metrics
        """
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, shuffle=False
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        self.scalers['standard'] = scaler
        
        # Define models
        models = {
            'Linear Regression': LinearRegression(),
            'Ridge Regression': Ridge(alpha=1.0),
            'Lasso Regression': Lasso(alpha=0.1),
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'XGBoost': xgb.XGBRegressor(n_estimators=100, random_state=42),
            'LightGBM': lgb.LGBMRegressor(n_estimators=100, random_state=42),
            'SVR': SVR(kernel='rbf', C=1.0, gamma='scale'),
            'Neural Network': MLPRegressor(hidden_layer_sizes=(100, 50), 
                                         max_iter=500, random_state=42)
        }
        
        results = {}
        
        for name, model in models.items():
            print(f"Training {name}...")
            
            # Train model
            if name in ['SVR', 'Neural Network']:
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            # Calculate metrics
            mse = mean_squared_error(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            rmse = np.sqrt(mse)
            
            results[name] = {
                'model': model,
                'mse': mse,
                'mae': mae,
                'r2': r2,
                'rmse': rmse,
                'predictions': y_pred
            }
            
            # Store feature importance for tree-based models
            if hasattr(model, 'feature_importances_'):
                self.feature_importance[name] = model.feature_importances_
            
            print(f"{name} - RMSE: {rmse:.4f}, R²: {r2:.4f}")
        
        self.models.update(results)
        return results
    
    def train_lstm_model(self, X, y, test_size=0.2, sequence_length=60):
        """
        Train LSTM model for time series prediction
        
        Args:
            X (np.array): Feature matrix
            y (np.array): Target vector
            test_size (float): Test set size
            sequence_length (int): Length of sequences for LSTM
        
        Returns:
            dict: LSTM model performance metrics
        """
        # Split data
        split_idx = int(len(X) * (1 - test_size))
        X_train, X_test = X[:split_idx], X[split_idx:]
        y_train, y_test = y[:split_idx], y[split_idx:]
        
        # Scale features
        scaler = MinMaxScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        self.scalers['minmax'] = scaler
        
        # Create sequences for LSTM
        def create_sequences(X, y, seq_len):
            X_seq, y_seq = [], []
            for i in range(seq_len, len(X)):
                X_seq.append(X[i-seq_len:i])
                y_seq.append(y[i])
            return np.array(X_seq), np.array(y_seq)
        
        X_train_seq, y_train_seq = create_sequences(X_train_scaled, y_train, sequence_length)
        X_test_seq, y_test_seq = create_sequences(X_test_scaled, y_test, sequence_length)
        
        # Build LSTM model
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=(sequence_length, X.shape[1])),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25),
            Dense(1)
        ])
        
        model.compile(optimizer=Adam(learning_rate=0.001), loss='mse')
        
        # Train model
        history = model.fit(
            X_train_seq, y_train_seq,
            epochs=50,
            batch_size=32,
            validation_split=0.1,
            verbose=0
        )
        
        # Make predictions
        y_pred = model.predict(X_test_seq, verbose=0).flatten()
        
        # Calculate metrics
        mse = mean_squared_error(y_test_seq, y_pred)
        mae = mean_absolute_error(y_test_seq, y_pred)
        r2 = r2_score(y_test_seq, y_pred)
        rmse = np.sqrt(mse)
        
        results = {
            'LSTM': {
                'model': model,
                'mse': mse,
                'mae': mae,
                'r2': r2,
                'rmse': rmse,
                'predictions': y_pred,
                'history': history
            }
        }
        
        self.models.update(results)
        print(f"LSTM - RMSE: {rmse:.4f}, R²: {r2:.4f}")
        
        return results
    
    def optimize_hyperparameters(self, X, y, model_name='Random Forest'):
        """
        Optimize hyperparameters for a specific model
        
        Args:
            X (np.array): Feature matrix
            y (np.array): Target vector
            model_name (str): Name of the model to optimize
        
        Returns:
            dict: Best parameters and performance
        """
        # Define parameter grids
        param_grids = {
            'Random Forest': {
                'n_estimators': [50, 100, 200],
                'max_depth': [None, 10, 20],
                'min_samples_split': [2, 5, 10]
            },
            'XGBoost': {
                'n_estimators': [50, 100, 200],
                'max_depth': [3, 6, 9],
                'learning_rate': [0.01, 0.1, 0.2]
            },
            'LightGBM': {
                'n_estimators': [50, 100, 200],
                'max_depth': [3, 6, 9],
                'learning_rate': [0.01, 0.1, 0.2]
            }
        }
        
        if model_name not in param_grids:
            print(f"Hyperparameter optimization not available for {model_name}")
            return None
        
        # Get base model
        base_models = {
            'Random Forest': RandomForestRegressor(random_state=42),
            'XGBoost': xgb.XGBRegressor(random_state=42),
            'LightGBM': lgb.LGBMRegressor(random_state=42)
        }
        
        # Perform grid search
        grid_search = GridSearchCV(
            base_models[model_name],
            param_grids[model_name],
            cv=5,
            scoring='neg_mean_squared_error',
            n_jobs=-1
        )
        
        grid_search.fit(X, y)
        
        print(f"Best parameters for {model_name}: {grid_search.best_params_}")
        print(f"Best CV score: {-grid_search.best_score_:.4f}")
        
        return {
            'best_params': grid_search.best_params_,
            'best_score': -grid_search.best_score_,
            'best_model': grid_search.best_estimator_
        }
    
    def predict_future_prices(self, data, model_name, days_ahead=30):
        """
        Predict future prices using trained model
        
        Args:
            data (pd.DataFrame): Recent market data
            model_name (str): Name of the model to use
            days_ahead (int): Number of days to predict ahead
        
        Returns:
            np.array: Predicted prices
        """
        if model_name not in self.models:
            print(f"Model {model_name} not found. Available models: {list(self.models.keys())}")
            return None
        
        model = self.models[model_name]['model']
        
        # Prepare features for prediction
        X, _, feature_columns = self.prepare_features(data)
        
        # Use the last row for prediction
        last_features = X[-1:].copy()
        
        predictions = []
        current_features = last_features.copy()
        
        for _ in range(days_ahead):
            # Make prediction
            if model_name in ['SVR', 'Neural Network']:
                pred = model.predict(self.scalers['standard'].transform(current_features))[0]
            elif model_name == 'LSTM':
                # For LSTM, we need to reshape and use sequences
                pred = model.predict(current_features.reshape(1, 1, -1), verbose=0)[0][0]
            else:
                pred = model.predict(current_features)[0]
            
            predictions.append(pred)
            
            # Update features for next prediction (simplified approach)
            # In practice, you might want to use more sophisticated feature updating
            current_features[0, 0] = pred  # Update close price
            
        return np.array(predictions)
    
    def get_feature_importance(self, model_name, feature_columns, top_n=20):
        """
        Get feature importance for tree-based models
        
        Args:
            model_name (str): Name of the model
            feature_columns (list): List of feature column names
            top_n (int): Number of top features to return
        
        Returns:
            pd.DataFrame: Feature importance dataframe
        """
        if model_name not in self.feature_importance:
            print(f"Feature importance not available for {model_name}")
            return None
        
        importance = self.feature_importance[model_name]
        
        # Create importance dataframe
        importance_df = pd.DataFrame({
            'feature': feature_columns,
            'importance': importance
        }).sort_values('importance', ascending=False)
        
        return importance_df.head(top_n)
    
    def evaluate_model_performance(self, model_name):
        """
        Evaluate model performance metrics
        
        Args:
            model_name (str): Name of the model
        
        Returns:
            dict: Performance metrics
        """
        if model_name not in self.models:
            print(f"Model {model_name} not found")
            return None
        
        metrics = self.models[model_name]
        
        print(f"\n{model_name} Performance Metrics:")
        print(f"RMSE: {metrics['rmse']:.4f}")
        print(f"MAE: {metrics['mae']:.4f}")
        print(f"R² Score: {metrics['r2']:.4f}")
        print(f"MSE: {metrics['mse']:.4f}")
        
        return metrics

# Example usage
if __name__ == "__main__":
    # Initialize predictor
    predictor = MarketPredictor()
    
    # Load sample data
    from data_loader import DataLoader
    
    loader = DataLoader()
    data = loader.load_stock_data('AAPL', period='2y')
    
    if data is not None:
        # Prepare features
        X, y, feature_columns = predictor.prepare_features(data)
        
        print(f"Prepared {X.shape[0]} samples with {X.shape[1]} features")
        
        # Train traditional models
        print("\nTraining traditional models...")
        results = predictor.train_traditional_models(X, y)
        
        # Train LSTM model
        print("\nTraining LSTM model...")
        lstm_results = predictor.train_lstm_model(X, y)
        
        # Get feature importance
        print("\nTop 10 Most Important Features:")
        importance_df = predictor.get_feature_importance('Random Forest', feature_columns)
        if importance_df is not None:
            print(importance_df)
        
        # Predict future prices
        print("\nPredicting future prices...")
        future_prices = predictor.predict_future_prices(data.tail(100), 'Random Forest', days_ahead=10)
        if future_prices is not None:
            print(f"Next 10 days predictions: {future_prices}")
