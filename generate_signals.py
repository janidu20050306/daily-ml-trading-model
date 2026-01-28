"""
Generate trading signals using trained models
"""
import sys
import os
import pandas as pd
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_pipeline import DataPipeline
from feature_engineering import FeatureEngineer
from ensemble_model import EnsembleMLSystem

def generate_signals(symbols: list, model_dir: str = 'models'):
    """
    Generate trading signals for given symbols
    
    Args:
        symbols: List of stock symbols
        model_dir: Directory containing trained models
    
    Returns:
        DataFrame with signals
    """
    print("=" * 70)
    print(" GENERATING TRADING SIGNALS")
    print("=" * 70)
    
    # Load trained models
    print(f"\n[1/3] Loading trained models from {model_dir}/...")
    ensemble = EnsembleMLSystem()
    ensemble.load_all_models(model_dir)
    print("✓ Models loaded")
    
    # Fetch latest data
    print(f"\n[2/3] Fetching latest data for {len(symbols)} symbols...")
    pipeline = DataPipeline()
    engineer = FeatureEngineer()
    
    all_signals = []
    
    for symbol in symbols:
        print(f"\n  Processing {symbol}...")
        
        # Get recent data
        df = pipeline.fetch_stock_data(symbol, period='3mo')
        
        if df is None or df.empty:
            print(f"    ✗ No data available")
            continue
        
        # Calculate features
        df_features = engineer.calculate_all_features(df)
        
        # Get latest row
        latest = df_features.iloc[-1:].copy()
        
        # Make prediction
        prediction = ensemble.predict(latest)
        
        # Get current price
        current_price = float(latest['Close'].values[0])
        
        # Calculate stop loss and take profit (simple ATR-based)
        atr = float(latest['atr_14'].values[0]) if 'atr_14' in latest.columns else current_price * 0.02
        stop_loss = current_price - (2 * atr)
        take_profit = current_price + (3 * atr)
        
        signal_data = {
            'symbol': symbol,
            'date': datetime.now().strftime('%Y-%m-%d'),
            'signal': prediction['signal'][0],
            'probability': float(prediction['probability'][0]),
            'current_price': current_price,
            'stop_loss': stop_loss,
            'take_profit': take_profit,
            'risk_reward_ratio': (take_profit - current_price) / (current_price - stop_loss),
            'rsi_14': float(latest['rsi_14'].values[0]) if 'rsi_14' in latest.columns else None,
            'macd_hist': float(latest['macd_hist'].values[0]) if 'macd_hist' in latest.columns else None
        }
        
        all_signals.append(signal_data)
        
        print(f"    Signal: {signal_data['signal']} (probability: {signal_data['probability']:.2%})")
        print(f"    Price: ${current_price:.2f} | SL: ${stop_loss:.2f} | TP: ${take_profit:.2f}")
    
    # Create DataFrame
    signals_df = pd.DataFrame(all_signals)
    
    # Sort by probability
    signals_df = signals_df.sort_values('probability', ascending=False)
    
    print(f"\n[3/3] Signal Generation Complete")
    print("=" * 70)
    
    return signals_df

def main():
    """Main signal generation"""
    
    # Watchlist
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'NVDA', 'AMD', 'META', 'AMZN', 'SPY', 'QQQ']
    
    # Generate signals
    signals_df = generate_signals(symbols)
    
    # Display results
    print("\n" + "=" * 70)
    print(" TRADING SIGNALS")
    print("=" * 70)
    
    print("\nBUY Signals (sorted by probability):")
    buy_signals = signals_df[signals_df['signal'] == 'BUY']
    
    if len(buy_signals) > 0:
        print(buy_signals[['symbol', 'probability', 'current_price', 'stop_loss', 'take_profit', 'risk_reward_ratio']].to_string(index=False))
    else:
        print("  No BUY signals generated")
    
    print("\n\nAll Signals:")
    print(signals_df[['symbol', 'signal', 'probability', 'current_price']].to_string(index=False))
    
    # Save signals
    os.makedirs('data/signals', exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_path = f'data/signals/signals_{timestamp}.csv'
    signals_df.to_csv(output_path, index=False)
    
    print(f"\n✓ Signals saved to {output_path}")
    
    return signals_df

if __name__ == '__main__':
    try:
        signals = main()
    except Exception as e:
        print(f"\n✗ Signal generation failed: {e}")
        import traceback
        traceback.print_exc()
