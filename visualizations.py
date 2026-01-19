"""
Visualization Script: Creating Insightful Charts
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

# Load and prepare data
print("Loading data for visualizations...")
fear_greed = pd.read_csv('fear_greed_index.csv')
historical_data = pd.read_csv('historical_data.csv')

fear_greed['date'] = pd.to_datetime(fear_greed['date'])
historical_data['Timestamp'] = pd.to_datetime(historical_data['Timestamp'], unit='ms')
historical_data['Date'] = historical_data['Timestamp'].dt.date
historical_data['Date'] = pd.to_datetime(historical_data['Date'])

# Merge datasets
merged_data = historical_data.merge(
    fear_greed[['date', 'value', 'classification']], 
    left_on='Date', 
    right_on='date', 
    how='left'
)
merged_data.rename(columns={'value': 'sentiment_value', 'classification': 'sentiment'}, inplace=True)

# Filter PnL data
pnl_data = merged_data[merged_data['Closed PnL'].notna() & (merged_data['Closed PnL'] != 0)].copy()
pnl_data['is_profitable'] = pnl_data['Closed PnL'] > 0

print(f"Creating visualizations with {len(pnl_data)} PnL records...")

# ============================================================================
# VISUALIZATION 1: Sentiment Distribution Over Time
# ============================================================================
fig, axes = plt.subplots(2, 1, figsize=(14, 10))

# Plot 1: Sentiment value over time
axes[0].plot(fear_greed['date'], fear_greed['value'], linewidth=1, alpha=0.7)
axes[0].axhline(y=50, color='gray', linestyle='--', alpha=0.5, label='Neutral (50)')
axes[0].fill_between(fear_greed['date'], 0, 25, alpha=0.2, color='red', label='Extreme Fear')
axes[0].fill_between(fear_greed['date'], 75, 100, alpha=0.2, color='green', label='Extreme Greed')
axes[0].set_title('Bitcoin Fear & Greed Index Over Time', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Date')
axes[0].set_ylabel('Sentiment Value')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Plot 2: Sentiment classification distribution
sentiment_counts = fear_greed['classification'].value_counts()
axes[1].bar(sentiment_counts.index, sentiment_counts.values, color=['darkred', 'red', 'gray', 'green', 'darkgreen'])
axes[1].set_title('Distribution of Sentiment Classifications', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Sentiment')
axes[1].set_ylabel('Number of Days')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('sentiment_overview.png', dpi=300, bbox_inches='tight')
print("✓ Saved: sentiment_overview.png")
plt.close()

# ============================================================================
# VISUALIZATION 2: PnL Performance by Sentiment
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Plot 1: Average PnL by sentiment
sentiment_pnl = pnl_data.groupby('sentiment')['Closed PnL'].mean().sort_values()
colors = ['darkred' if x < 0 else 'darkgreen' for x in sentiment_pnl.values]
axes[0, 0].barh(sentiment_pnl.index, sentiment_pnl.values, color=colors)
axes[0, 0].set_title('Average PnL by Market Sentiment', fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel('Average Closed PnL')
axes[0, 0].axvline(x=0, color='black', linestyle='--', linewidth=1)

# Plot 2: Win rate by sentiment
win_rate = pnl_data.groupby('sentiment')['is_profitable'].mean() * 100
axes[0, 1].bar(win_rate.index, win_rate.values, color='steelblue')
axes[0, 1].axhline(y=50, color='red', linestyle='--', alpha=0.7, label='50% Win Rate')
axes[0, 1].set_title('Win Rate by Market Sentiment', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Win Rate (%)')
axes[0, 1].tick_params(axis='x', rotation=45)
axes[0, 1].legend()

# Plot 3: Trade count by sentiment
trade_counts = pnl_data['sentiment'].value_counts()
axes[1, 0].bar(trade_counts.index, trade_counts.values, color='coral')
axes[1, 0].set_title('Number of Trades by Sentiment', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Trade Count')
axes[1, 0].tick_params(axis='x', rotation=45)

# Plot 4: PnL distribution by sentiment (box plot)
sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
available_sentiments = [s for s in sentiment_order if s in pnl_data['sentiment'].unique()]
sns.boxplot(data=pnl_data, x='sentiment', y='Closed PnL', order=available_sentiments, ax=axes[1, 1])
axes[1, 1].set_title('PnL Distribution by Sentiment', fontsize=12, fontweight='bold')
axes[1, 1].tick_params(axis='x', rotation=45)
axes[1, 1].axhline(y=0, color='red', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('pnl_by_sentiment.png', dpi=300, bbox_inches='tight')
print("✓ Saved: pnl_by_sentiment.png")
plt.close()

# ============================================================================
# VISUALIZATION 3: Trading Behavior Analysis
# ============================================================================
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Plot 1: Buy vs Sell by sentiment
behavior = merged_data.groupby(['sentiment', 'Side']).size().unstack(fill_value=0)
behavior.plot(kind='bar', stacked=True, ax=axes[0, 0], color=['#2ecc71', '#e74c3c'])
axes[0, 0].set_title('Buy vs Sell Activity by Sentiment', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Number of Trades')
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].legend(title='Side')

# Plot 2: Average trade size by sentiment
trade_size = merged_data.groupby('sentiment')['Size USD'].mean().sort_values()
axes[0, 1].barh(trade_size.index, trade_size.values, color='purple')
axes[0, 1].set_title('Average Trade Size by Sentiment', fontsize=12, fontweight='bold')
axes[0, 1].set_xlabel('Average Size (USD)')

# Plot 3: Sentiment value vs PnL scatter
sample_data = pnl_data.sample(min(5000, len(pnl_data)))
scatter = axes[1, 0].scatter(sample_data['sentiment_value'], sample_data['Closed PnL'], 
                            c=sample_data['sentiment_value'], cmap='RdYlGn', alpha=0.5, s=20)
axes[1, 0].axhline(y=0, color='black', linestyle='--', alpha=0.5)
axes[1, 0].axvline(x=50, color='black', linestyle='--', alpha=0.5)
axes[1, 0].set_title('Sentiment Value vs PnL', fontsize=12, fontweight='bold')
axes[1, 0].set_xlabel('Sentiment Value (0=Fear, 100=Greed)')
axes[1, 0].set_ylabel('Closed PnL')
plt.colorbar(scatter, ax=axes[1, 0], label='Sentiment')

# Plot 4: Cumulative PnL by sentiment category
for sentiment in available_sentiments:
    sentiment_trades = pnl_data[pnl_data['sentiment'] == sentiment].sort_values('Timestamp')
    if len(sentiment_trades) > 0:
        cumulative_pnl = sentiment_trades['Closed PnL'].cumsum()
        axes[1, 1].plot(range(len(cumulative_pnl)), cumulative_pnl, label=sentiment, linewidth=2)

axes[1, 1].set_title('Cumulative PnL by Sentiment', fontsize=12, fontweight='bold')
axes[1, 1].set_xlabel('Trade Number')
axes[1, 1].set_ylabel('Cumulative PnL')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('trading_behavior.png', dpi=300, bbox_inches='tight')
print("✓ Saved: trading_behavior.png")
plt.close()

# ============================================================================
# VISUALIZATION 4: Temporal Patterns
# ============================================================================
merged_data['Hour'] = merged_data['Timestamp'].dt.hour
merged_data['DayOfWeek'] = merged_data['Timestamp'].dt.day_name()

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Plot 1: Trading activity by hour
hourly_activity = merged_data.groupby('Hour').size()
axes[0, 0].plot(hourly_activity.index, hourly_activity.values, marker='o', linewidth=2, markersize=6)
axes[0, 0].set_title('Trading Activity by Hour (UTC)', fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel('Hour of Day')
axes[0, 0].set_ylabel('Number of Trades')
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Average PnL by hour
if len(pnl_data) > 0:
    pnl_data['Hour'] = pnl_data['Timestamp'].dt.hour
    hourly_pnl = pnl_data.groupby('Hour')['Closed PnL'].mean()
    colors = ['green' if x > 0 else 'red' for x in hourly_pnl.values]
    axes[0, 1].bar(hourly_pnl.index, hourly_pnl.values, color=colors)
    axes[0, 1].axhline(y=0, color='black', linestyle='--', linewidth=1)
    axes[0, 1].set_title('Average PnL by Hour', fontsize=12, fontweight='bold')
    axes[0, 1].set_xlabel('Hour of Day')
    axes[0, 1].set_ylabel('Average PnL')

# Plot 3: Trading volume over time
daily_volume = merged_data.groupby('Date')['Size USD'].sum()
axes[1, 0].plot(daily_volume.index, daily_volume.values, linewidth=1.5, color='navy')
axes[1, 0].set_title('Daily Trading Volume', fontsize=12, fontweight='bold')
axes[1, 0].set_xlabel('Date')
axes[1, 0].set_ylabel('Total Volume (USD)')
axes[1, 0].tick_params(axis='x', rotation=45)
axes[1, 0].grid(True, alpha=0.3)

# Plot 4: Day of week analysis
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_activity = merged_data.groupby('DayOfWeek').size().reindex(day_order)
axes[1, 1].bar(range(len(dow_activity)), dow_activity.values, color='teal')
axes[1, 1].set_title('Trading Activity by Day of Week', fontsize=12, fontweight='bold')
axes[1, 1].set_xlabel('Day of Week')
axes[1, 1].set_ylabel('Number of Trades')
axes[1, 1].set_xticks(range(len(day_order)))
axes[1, 1].set_xticklabels(day_order, rotation=45)

plt.tight_layout()
plt.savefig('temporal_patterns.png', dpi=300, bbox_inches='tight')
print("✓ Saved: temporal_patterns.png")
plt.close()

# ============================================================================
# VISUALIZATION 5: Coin Performance
# ============================================================================
# Top coins by volume
top_coins = merged_data.groupby('Coin')['Size USD'].sum().sort_values(ascending=False).head(10)

fig, axes = plt.subplots(2, 1, figsize=(14, 10))

# Plot 1: Top coins by volume
axes[0].barh(range(len(top_coins)), top_coins.values, color='skyblue')
axes[0].set_yticks(range(len(top_coins)))
axes[0].set_yticklabels(top_coins.index)
axes[0].set_title('Top 10 Coins by Trading Volume', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Total Volume (USD)')

# Plot 2: Top coins by PnL
if len(pnl_data) > 0:
    coin_pnl = pnl_data.groupby('Coin')['Closed PnL'].agg(['sum', 'count'])
    coin_pnl = coin_pnl[coin_pnl['count'] >= 10].sort_values('sum', ascending=False).head(10)
    colors = ['green' if x > 0 else 'red' for x in coin_pnl['sum'].values]
    axes[1].barh(range(len(coin_pnl)), coin_pnl['sum'].values, color=colors)
    axes[1].set_yticks(range(len(coin_pnl)))
    axes[1].set_yticklabels(coin_pnl.index)
    axes[1].set_title('Top 10 Coins by Total PnL (min 10 trades)', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Total PnL')
    axes[1].axvline(x=0, color='black', linestyle='--', linewidth=1)

plt.tight_layout()
plt.savefig('coin_performance.png', dpi=300, bbox_inches='tight')
print("✓ Saved: coin_performance.png")
plt.close()

print("\n" + "="*80)
print("All visualizations created successfully!")
print("="*80)
print("\nGenerated files:")
print("  1. sentiment_overview.png")
print("  2. pnl_by_sentiment.png")
print("  3. trading_behavior.png")
print("  4. temporal_patterns.png")
print("  5. coin_performance.png")
