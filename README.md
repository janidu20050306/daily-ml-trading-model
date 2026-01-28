# ML Trading System

Advanced machine learning-based stock trading system using ensemble models (Random Forest + XGBoost) with comprehensive technical analysis.

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Train Models

```bash
python train_models.py
```

This will:

- Fetch 2 years of historical data for 8 major stocks
- Calculate 50+ technical indicators
- Train Random Forest and XGBoost models
- Save trained models to `models/` directory

### 3. Generate Trading Signals

```bash
python generate_signals.py
```

This will:

- Load trained models
- Fetch latest market data
- Generate BUY/HOLD signals with probabilities
- Calculate stop loss and take profit levels
- Save signals to `data/signals/`

## 📁 Project Structure

```
daily trading atomation/
├── src/
│   ├── data_pipeline.py          # Data ingestion from Yahoo Finance
│   ├── feature_engineering.py    # Technical indicator calculations
│   └── ensemble_model.py         # ML models (RF, XGBoost, Ensemble)
├── config/
│   └── config.py                 # Configuration management
├── tests/
│   └── test_pipeline.py          # Pipeline tests
├── data/
│   ├── raw/                      # Raw OHLCV data
│   ├── processed/                # Processed features
│   └── signals/                  # Generated signals
├── models/                       # Trained model artifacts
├── train_models.py               # Main training script
├── generate_signals.py           # Signal generation script
└── requirements.txt              # Python dependencies
```

## 🎯 Features

### Data Pipeline

- Automated data ingestion from Yahoo Finance
- Local storage in Parquet format
- Support for multiple symbols
- Historical data management

### Feature Engineering (50+ Indicators)

- **Momentum**: RSI (14, 21), MACD, CCI, Williams %R
- **Trend**: EMA (9, 21, 50, 200), SMA (20, 50, 200), ADX
- **Volatility**: Bollinger Bands, ATR
- **Volume**: OBV, Volume ratios
- **Oscillators**: Stochastic (K, D)

### ML Models

- **Random Forest**: 200 estimators, balanced classes
- **XGBoost**: Gradient boosting with optimized parameters
- **Ensemble**: Weighted voting system (50% RF, 50% XGB)

### Signal Generation

- Binary classification (BUY/HOLD)
- Probability scores for confidence
- Automatic stop loss calculation (2x ATR)
- Take profit targets (3x ATR)
- Risk-reward ratio analysis

## 📊 Model Performance

After training, check `models/training_results.csv` for:

- Accuracy
- Precision
- Recall
- F1 Score
- AUC-ROC
- Cross-validation scores

## 🔧 Configuration

Edit `.env` file (copy from `.env.example`):

```env
# Trading Configuration
WATCHLIST=AAPL,MSFT,GOOGL,TSLA,NVDA,AMD,META,AMZN
INITIAL_CAPITAL=100000
RISK_PER_TRADE=0.02
MAX_POSITIONS=5

# Model Configuration
PREDICTION_THRESHOLD=0.65
ENSEMBLE_WEIGHTS=0.5,0.5,0.0
```

## 📈 Usage Examples

### Train on Custom Symbols

```python
from src.data_pipeline import DataPipeline
from src.feature_engineering import FeatureEngineer
from src.ensemble_model import EnsembleMLSystem

# Fetch data
pipeline = DataPipeline()
df = pipeline.fetch_stock_data('AAPL', period='2y')

# Engineer features
engineer = FeatureEngineer()
df_features = engineer.calculate_all_features(df)
df_labeled = engineer.create_labels(df_features)

# Train model
ensemble = EnsembleMLSystem()
results = ensemble.train_all_models(df_labeled)
ensemble.save_all_models('models/')
```

### Generate Signals for Single Stock

```python
from src.ensemble_model import EnsembleMLSystem
from src.data_pipeline import DataPipeline
from src.feature_engineering import FeatureEngineer

# Load model
ensemble = EnsembleMLSystem()
ensemble.load_all_models('models/')

# Get latest data
pipeline = DataPipeline()
df = pipeline.fetch_stock_data('AAPL', period='1mo')

# Calculate features
engineer = FeatureEngineer()
df_features = engineer.calculate_all_features(df)

# Predict
latest = df_features.iloc[-1:]
prediction = ensemble.predict(latest)

print(f"Signal: {prediction['signal'][0]}")
print(f"Probability: {prediction['probability'][0]:.2%}")
```

## 🧪 Testing

Run tests:

```bash
python tests/test_pipeline.py
```

## 📝 Next Steps

1. **Backtesting**: Implement Backtrader integration for historical validation
2. **GCP Deployment**: Deploy to Google Cloud Platform with Vertex AI
3. **Sentiment Analysis**: Add news sentiment using News API
4. **Portfolio Optimization**: Implement Modern Portfolio Theory
5. **Automated Trading**: Connect to Alpaca API (paper trading)

## ⚠️ Disclaimer

This system is for educational purposes only. Past performance does not guarantee future results. Always do your own research and never invest more than you can afford to lose.

## 📄 License

MIT License - See LICENSE file for details
