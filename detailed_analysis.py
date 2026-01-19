"""
Detailed Analysis: Trader Performance vs Market Sentiment
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Load and prepare data
print("Loading data...")
fear_greed = pd.read_csv('fear_greed_index.csv')
historical_data = pd.read_csv('historical_data.csv')

# Preprocessing
fear_greed['date'] = pd.to_datetime(fear_greed['date'])
historical_data['Timestamp'] = pd.to_datetime(historical_data['Timestamp'], unit='ms')
historical_data['Date'] = historical_data['Timestamp'].dt.date
historical_data['Date'] = pd.to_datetime(historical_data['Date'])

# Merge datasets
print("\nMerging trading data with sentiment data...")
merged_data = historical_data.merge(
    fear_greed[['date', 'value', 'classification']], 
    left_on='Date', 
    right_on='date', 
    how='left'
)
merged_data.rename(columns={'value': 'sentiment_value', 'classification': 'sentiment'}, inplace=True)

print(f"Merged dataset: {len(merged_data)} records")
print(f"Records with sentiment data: {merged_data['sentiment'].notna().sum()}")

# ============================================================================
# ANALYSIS 1: PnL Performance by Sentiment
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 1: Trader Performance by Market Sentiment")
print("="*80)

# Filter trades with closed PnL
pnl_data = merged_data[merged_data['Closed PnL'].notna() & (merged_data['Closed PnL'] != 0)].copy()
print(f"\nTrades with PnL data: {len(pnl_data)}")

# Group by sentiment
sentiment_performance = pnl_data.groupby('sentiment').agg({
    'Closed PnL': ['mean', 'median', 'sum', 'count', 'std'],
    'Size USD': ['mean', 'sum']
}).round(2)

print("\nPerformance by Sentiment:")
print(sentiment_performance)

# Calculate win rate by sentiment
pnl_data['is_profitable'] = pnl_data['Closed PnL'] > 0
win_rate = pnl_data.groupby('sentiment')['is_profitable'].agg(['mean', 'count'])
win_rate.columns = ['Win Rate', 'Trade Count']
win_rate['Win Rate'] = (win_rate['Win Rate'] * 100).round(2)

print("\nWin Rate by Sentiment:")
print(win_rate)

# ============================================================================
# ANALYSIS 2: Trading Behavior by Sentiment
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 2: Trading Behavior Patterns")
print("="*80)

# Buy vs Sell behavior
behavior = merged_data.groupby(['sentiment', 'Side']).size().unstack(fill_value=0)
behavior['Total'] = behavior.sum(axis=1)
behavior['Buy_Ratio'] = (behavior.get('BUY', 0) / behavior['Total'] * 100).round(2)

print("\nTrading Activity by Sentiment:")
print(behavior)

# Average trade size by sentiment
trade_size = merged_data.groupby('sentiment')['Size USD'].agg(['mean', 'median', 'std']).round(2)
print("\nAverage Trade Size by Sentiment:")
print(trade_size)

# ============================================================================
# ANALYSIS 3: Coin-Specific Performance
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 3: Coin-Specific Performance")
print("="*80)

# Top coins by trading volume
top_coins = merged_data.groupby('Coin')['Size USD'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Coins by Trading Volume:")
print(top_coins)

# Performance by coin and sentiment
coin_sentiment = pnl_data.groupby(['Coin', 'sentiment'])['Closed PnL'].agg(['mean', 'count'])
coin_sentiment = coin_sentiment[coin_sentiment['count'] >= 5]  # Filter for significance
print("\nCoin Performance by Sentiment (min 5 trades):")
print(coin_sentiment.sort_values('mean', ascending=False).head(20))

# ============================================================================
# ANALYSIS 4: Temporal Patterns
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 4: Temporal Trading Patterns")
print("="*80)

# Add time features
merged_data['Hour'] = merged_data['Timestamp'].dt.hour
merged_data['DayOfWeek'] = merged_data['Timestamp'].dt.dayofweek
merged_data['Month'] = merged_data['Timestamp'].dt.month

# Trading activity by hour
hourly_activity = merged_data.groupby('Hour').size()
print("\nMost Active Trading Hours:")
print(hourly_activity.sort_values(ascending=False).head(10))

# PnL by hour
if len(pnl_data) > 0:
    pnl_data['Hour'] = pnl_data['Timestamp'].dt.hour
    hourly_pnl = pnl_data.groupby('Hour')['Closed PnL'].mean().sort_values(ascending=False)
    print("\nMost Profitable Trading Hours:")
    print(hourly_pnl.head(10))

# ============================================================================
# ANALYSIS 5: Leverage Analysis
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 5: Leverage Impact on Performance")
print("="*80)

if 'Leverage' in pnl_data.columns:
    leverage_data = pnl_data[pnl_data['Leverage'].notna()].copy()
    if len(leverage_data) > 0:
        leverage_performance = leverage_data.groupby('Leverage').agg({
            'Closed PnL': ['mean', 'count'],
            'Size USD': 'mean'
        }).round(2)
        print("\nPerformance by Leverage:")
        print(leverage_performance.head(20))
    else:
        print("\nNo leverage data available in the dataset")
else:
    print("\nLeverage column not found in the dataset")

# ============================================================================
# ANALYSIS 6: Sentiment Value Correlation
# ============================================================================
print("\n" + "="*80)
print("ANALYSIS 6: Correlation Analysis")
print("="*80)

# Correlation between sentiment value and PnL
correlation_data = pnl_data[['sentiment_value', 'Closed PnL', 'Size USD']].dropna()
if len(correlation_data) > 0:
    correlation = correlation_data.corr()
    print("\nCorrelation Matrix:")
    print(correlation)
    
    # Statistical test
    if len(correlation_data) > 30:
        corr_coef, p_value = stats.pearsonr(
            correlation_data['sentiment_value'], 
            correlation_data['Closed PnL']
        )
        print(f"\nPearson Correlation (Sentiment vs PnL):")
        print(f"  Coefficient: {corr_coef:.4f}")
        print(f"  P-value: {p_value:.4f}")
        print(f"  Significant: {'Yes' if p_value < 0.05 else 'No'}")

print("\n" + "="*80)
print("Detailed analysis complete!")
print("="*80)
