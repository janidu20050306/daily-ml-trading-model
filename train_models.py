"""
Main training script for ML Trading System
Run this to train the ensemble models
"""
import sys
import os
import pandas as pd

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_pipeline import DataPipeline
from feature_engineering import FeatureEngineer
from ensemble_model import EnsembleMLSystem

def main():
    """Main training pipeline"""
    print("=" * 70)
    print(" ML TRADING SYSTEM - TRAINING PIPELINE")
    print("=" * 70)
    
    # Configuration
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'TSLA', 'NVDA', 'AMD', 'META', 'AMZN']
    period = '2y'  # 2 years of historical data
    
    # Step 1: Data Ingestion
    print("\n[STEP 1/4] DATA INGESTION")
    print("-" * 70)
    
    pipeline = DataPipeline(storage_path='data/raw')
    
    all_data = []
    for symbol in symbols:
        print(f"  Fetching {symbol}...")
        df = pipeline.fetch_stock_data(symbol, period=period)
        
        if df is not None:
            pipeline.save_to_local(df, symbol)
            all_data.append(df)
        else:
            print(f"  ✗ Failed to fetch {symbol}")
    
    if not all_data:
        print("\n✗ No data fetched. Exiting.")
        return
    
    # Combine all data
    combined_df = pd.concat(all_data, ignore_index=True)
    print(f"\n✓ Total data points: {len(combined_df)} rows across {len(all_data)} symbols")
    
    # Step 2: Feature Engineering
    print("\n[STEP 2/4] FEATURE ENGINEERING")
    print("-" * 70)
    
    engineer = FeatureEngineer()
    
    print("  Calculating technical indicators...")
    df_features = engineer.calculate_all_features(combined_df)
    
    print("  Creating labels...")
    df_labeled = engineer.create_labels(df_features, forward_days=5, threshold=0.02)
    
    # Remove NaN rows
    df_clean = df_labeled.dropna()
    
    print(f"\n✓ Features engineered: {df_clean.shape[1]} columns")
    print(f"✓ Clean dataset: {len(df_clean)} rows")
    print(f"  Label distribution:")
    print(f"    BUY:  {df_clean['label'].sum()} ({df_clean['label'].sum()/len(df_clean)*100:.1f}%)")
    print(f"    HOLD: {len(df_clean) - df_clean['label'].sum()} ({(1-df_clean['label'].sum()/len(df_clean))*100:.1f}%)")
    
    # Save processed data
    os.makedirs('data/processed', exist_ok=True)
    processed_path = 'data/processed/training_data.parquet'
    df_clean.to_parquet(processed_path, index=False)
    print(f"\n✓ Saved processed data to {processed_path}")
    
    # Step 3: Model Training
    print("\n[STEP 3/4] MODEL TRAINING")
    print("-" * 70)
    
    ensemble = EnsembleMLSystem(weights=[0.5, 0.5, 0.0])
    results = ensemble.train_all_models(df_clean, target_col='label')
    
    # Step 4: Save Models
    print("\n[STEP 4/4] SAVING MODELS")
    print("-" * 70)
    
    model_dir = 'models'
    ensemble.save_all_models(model_dir)
    
    # Save training results
    results_df = pd.DataFrame(results).T
    results_path = os.path.join(model_dir, 'training_results.csv')
    results_df.to_csv(results_path)
    print(f"✓ Saved training results to {results_path}")
    
    # Final Summary
    print("\n" + "=" * 70)
    print(" TRAINING COMPLETE")
    print("=" * 70)
    
    print("\nModel Performance Summary:")
    print(results_df.to_string())
    
    print(f"\nModels saved to: {model_dir}/")
    print(f"  - random_forest.pkl")
    print(f"  - xgboost.pkl")
    print(f"  - feature_columns.pkl")
    
    print("\nNext steps:")
    print("  1. Review model performance metrics")
    print("  2. Run backtesting: python run_backtest.py")
    print("  3. Generate predictions: python generate_signals.py")
    
    return ensemble, results

if __name__ == '__main__':
    try:
        ensemble, results = main()
        print("\n✓ Training pipeline completed successfully!")
    except Exception as e:
        print(f"\n✗ Training failed: {e}")
        import traceback
        traceback.print_exc()
