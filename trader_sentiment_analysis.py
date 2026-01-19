"""
Trader Behavior & Market Sentiment Analysis
Assignment for Junior Data Scientist Position

This script analyzes the relationship between Bitcoin market sentiment (Fear/Greed Index)
and trader performance on Hyperliquid exchange.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*80)
print("TRADER BEHAVIOR & MARKET SENTIMENT ANALYSIS")
print("="*80)

# Load datasets
print("\n1. Loading datasets...")
fear_greed = pd.read_csv('fear_greed_index.csv')
historical_data = pd.read_csv('historical_data.csv')

print(f"   - Fear/Greed Index: {len(fear_greed)} records")
print(f"   - Historical Trading Data: {len(historical_data)} records")

# Data preprocessing
print("\n2. Preprocessing data...")

# Convert timestamps
fear_greed['date'] = pd.to_datetime(fear_greed['date'])
historical_data['Timestamp'] = pd.to_datetime(historical_data['Timestamp'], unit='ms')
historical_data['Date'] = historical_data['Timestamp'].dt.date
historical_data['Date'] = pd.to_datetime(historical_data['Date'])

print(f"   - Date range (Fear/Greed): {fear_greed['date'].min()} to {fear_greed['date'].max()}")
print(f"   - Date range (Trading): {historical_data['Date'].min()} to {historical_data['Date'].max()}")

# Basic statistics
print("\n3. Dataset Overview:")
print("\n   Fear/Greed Index Distribution:")
print(fear_greed['classification'].value_counts())
print(f"\n   Average Fear/Greed Value: {fear_greed['value'].mean():.2f}")

print("\n   Trading Data Overview:")
print(f"   - Unique Traders: {historical_data['Account'].nunique()}")
print(f"   - Unique Coins: {historical_data['Coin'].nunique()}")
print(f"   - Total Trades: {len(historical_data)}")
print(f"   - Buy Trades: {(historical_data['Side'] == 'BUY').sum()}")
print(f"   - Sell Trades: {(historical_data['Side'] == 'SELL').sum()}")

print("\n" + "="*80)
print("Analysis complete! Proceeding to detailed analysis...")
print("="*80)
