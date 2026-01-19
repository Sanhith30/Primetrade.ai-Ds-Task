"""
Generate Comprehensive Insights Report
"""

import pandas as pd
import numpy as np
from datetime import datetime

# Load and prepare data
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

# Generate report
report = []
report.append("="*80)
report.append("TRADER BEHAVIOR & MARKET SENTIMENT INSIGHTS REPORT")
report.append("="*80)
report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
report.append(f"\nAnalysis Period: {historical_data['Date'].min()} to {historical_data['Date'].max()}")
report.append(f"Total Trades Analyzed: {len(historical_data):,}")
report.append(f"Trades with PnL Data: {len(pnl_data):,}")

# KEY FINDING 1: Sentiment Impact on Performance
report.append("\n" + "="*80)
report.append("KEY FINDING 1: MARKET SENTIMENT SIGNIFICANTLY IMPACTS TRADER PERFORMANCE")
report.append("="*80)

sentiment_stats = pnl_data.groupby('sentiment').agg({
    'Closed PnL': ['mean', 'sum', 'count'],
    'is_profitable': 'mean'
}).round(4)

report.append("\nPerformance Metrics by Sentiment:")
for sentiment in sentiment_stats.index:
    if pd.notna(sentiment):
        avg_pnl = sentiment_stats.loc[sentiment, ('Closed PnL', 'mean')]
        total_pnl = sentiment_stats.loc[sentiment, ('Closed PnL', 'sum')]
        count = sentiment_stats.loc[sentiment, ('Closed PnL', 'count')]
        win_rate = sentiment_stats.loc[sentiment, ('is_profitable', 'mean')] * 100
        
        report.append(f"\n{sentiment}:")
        report.append(f"  - Average PnL: ${avg_pnl:.2f}")
        report.append(f"  - Total PnL: ${total_pnl:.2f}")
        report.append(f"  - Win Rate: {win_rate:.2f}%")
        report.append(f"  - Trade Count: {int(count):,}")

# Find best and worst sentiment
best_sentiment = sentiment_stats[('Closed PnL', 'mean')].idxmax()
worst_sentiment = sentiment_stats[('Closed PnL', 'mean')].idxmin()

report.append(f"\n✓ INSIGHT: Traders perform BEST during '{best_sentiment}' market conditions")
report.append(f"✓ INSIGHT: Traders perform WORST during '{worst_sentiment}' market conditions")

# KEY FINDING 2: Trading Behavior Patterns
report.append("\n" + "="*80)
report.append("KEY FINDING 2: TRADING BEHAVIOR VARIES BY SENTIMENT")
report.append("="*80)

behavior = merged_data.groupby(['sentiment', 'Side']).size().unstack(fill_value=0)
behavior['Total'] = behavior.sum(axis=1)
behavior['Buy_Ratio'] = (behavior.get('BUY', 0) / behavior['Total'] * 100).round(2)

report.append("\nBuy/Sell Ratio by Sentiment:")
for sentiment in behavior.index:
    if pd.notna(sentiment):
        buy_ratio = behavior.loc[sentiment, 'Buy_Ratio']
        total = behavior.loc[sentiment, 'Total']
        report.append(f"  {sentiment}: {buy_ratio:.1f}% BUY ({int(total):,} trades)")

# Trade size analysis
trade_size = merged_data.groupby('sentiment')['Size USD'].mean()
largest_size_sentiment = trade_size.idxmax()
smallest_size_sentiment = trade_size.idxmin()

report.append(f"\n✓ INSIGHT: Traders use LARGEST position sizes during '{largest_size_sentiment}'")
report.append(f"✓ INSIGHT: Traders use SMALLEST position sizes during '{smallest_size_sentiment}'")

# KEY FINDING 3: Temporal Patterns
report.append("\n" + "="*80)
report.append("KEY FINDING 3: TIME-BASED TRADING PATTERNS")
report.append("="*80)

merged_data['Hour'] = merged_data['Timestamp'].dt.hour
hourly_activity = merged_data.groupby('Hour').size()
peak_hour = hourly_activity.idxmax()
quiet_hour = hourly_activity.idxmin()

report.append(f"\nTrading Activity:")
report.append(f"  - Peak Hour: {peak_hour}:00 UTC ({hourly_activity[peak_hour]:,} trades)")
report.append(f"  - Quietest Hour: {quiet_hour}:00 UTC ({hourly_activity[quiet_hour]:,} trades)")

if len(pnl_data) > 0:
    pnl_data['Hour'] = pnl_data['Timestamp'].dt.hour
    hourly_pnl = pnl_data.groupby('Hour')['Closed PnL'].mean()
    best_hour = hourly_pnl.idxmax()
    worst_hour = hourly_pnl.idxmin()
    
    report.append(f"\nProfitability by Time:")
    report.append(f"  - Most Profitable Hour: {best_hour}:00 UTC (Avg PnL: ${hourly_pnl[best_hour]:.2f})")
    report.append(f"  - Least Profitable Hour: {worst_hour}:00 UTC (Avg PnL: ${hourly_pnl[worst_hour]:.2f})")

# KEY FINDING 4: Coin Performance
report.append("\n" + "="*80)
report.append("KEY FINDING 4: COIN-SPECIFIC INSIGHTS")
report.append("="*80)

top_volume_coins = merged_data.groupby('Coin')['Size USD'].sum().sort_values(ascending=False).head(5)
report.append("\nTop 5 Coins by Trading Volume:")
for i, (coin, volume) in enumerate(top_volume_coins.items(), 1):
    report.append(f"  {i}. {coin}: ${volume:,.2f}")

if len(pnl_data) > 0:
    coin_pnl = pnl_data.groupby('Coin').agg({
        'Closed PnL': ['sum', 'mean', 'count']
    })
    coin_pnl = coin_pnl[coin_pnl[('Closed PnL', 'count')] >= 10]
    top_pnl_coins = coin_pnl.sort_values(('Closed PnL', 'sum'), ascending=False).head(5)
    
    report.append("\nTop 5 Most Profitable Coins (min 10 trades):")
    for i, coin in enumerate(top_pnl_coins.index, 1):
        total_pnl = top_pnl_coins.loc[coin, ('Closed PnL', 'sum')]
        avg_pnl = top_pnl_coins.loc[coin, ('Closed PnL', 'mean')]
        count = top_pnl_coins.loc[coin, ('Closed PnL', 'count')]
        report.append(f"  {i}. {coin}: ${total_pnl:.2f} total (${avg_pnl:.2f} avg, {int(count)} trades)")

# KEY FINDING 5: Risk Patterns
report.append("\n" + "="*80)
report.append("KEY FINDING 5: RISK AND VOLATILITY PATTERNS")
report.append("="*80)

sentiment_volatility = pnl_data.groupby('sentiment')['Closed PnL'].std()
report.append("\nPnL Volatility by Sentiment:")
for sentiment in sentiment_volatility.sort_values(ascending=False).index:
    if pd.notna(sentiment):
        vol = sentiment_volatility[sentiment]
        report.append(f"  {sentiment}: ${vol:.2f} (std dev)")

most_volatile = sentiment_volatility.idxmax()
least_volatile = sentiment_volatility.idxmin()
report.append(f"\n✓ INSIGHT: HIGHEST volatility during '{most_volatile}' conditions")
report.append(f"✓ INSIGHT: LOWEST volatility during '{least_volatile}' conditions")

# STRATEGIC RECOMMENDATIONS
report.append("\n" + "="*80)
report.append("STRATEGIC RECOMMENDATIONS FOR TRADERS")
report.append("="*80)

# Calculate which sentiment has best risk-adjusted returns
risk_adjusted = (pnl_data.groupby('sentiment')['Closed PnL'].mean() / 
                pnl_data.groupby('sentiment')['Closed PnL'].std()).sort_values(ascending=False)

report.append("\n1. SENTIMENT-BASED STRATEGY:")
if len(risk_adjusted) > 0:
    best_risk_adj = risk_adjusted.index[0]
    report.append(f"   → Focus trading during '{best_risk_adj}' for best risk-adjusted returns")
    report.append(f"   → Consider reducing exposure during '{worst_sentiment}' conditions")

report.append("\n2. TIMING STRATEGY:")
report.append(f"   → Concentrate trading around {peak_hour}:00 UTC for highest liquidity")
if len(pnl_data) > 0:
    report.append(f"   → Target {best_hour}:00 UTC for potentially better profitability")

report.append("\n3. ASSET SELECTION:")
if len(top_pnl_coins) > 0:
    top_coin = top_pnl_coins.index[0]
    report.append(f"   → Prioritize {top_coin} based on historical performance")
    report.append(f"   → Diversify across top 5 performing assets")

report.append("\n4. RISK MANAGEMENT:")
report.append(f"   → Increase position sizes during '{least_volatile}' (lower risk)")
report.append(f"   → Reduce position sizes during '{most_volatile}' (higher risk)")
report.append(f"   → Maintain stop-losses especially during extreme sentiment periods")

# SUMMARY STATISTICS
report.append("\n" + "="*80)
report.append("SUMMARY STATISTICS")
report.append("="*80)

total_pnl = pnl_data['Closed PnL'].sum()
avg_pnl = pnl_data['Closed PnL'].mean()
median_pnl = pnl_data['Closed PnL'].median()
overall_win_rate = (pnl_data['is_profitable'].mean() * 100)

report.append(f"\nOverall Performance:")
report.append(f"  - Total PnL: ${total_pnl:,.2f}")
report.append(f"  - Average PnL per Trade: ${avg_pnl:.2f}")
report.append(f"  - Median PnL per Trade: ${median_pnl:.2f}")
report.append(f"  - Overall Win Rate: {overall_win_rate:.2f}%")

report.append(f"\nDataset Coverage:")
report.append(f"  - Unique Traders: {historical_data['Account'].nunique()}")
report.append(f"  - Unique Assets: {historical_data['Coin'].nunique()}")
report.append(f"  - Trading Days: {historical_data['Date'].nunique()}")
report.append(f"  - Total Volume: ${merged_data['Size USD'].sum():,.2f}")

report.append("\n" + "="*80)
report.append("END OF REPORT")
report.append("="*80)

# Save report
report_text = "\n".join(report)
with open('INSIGHTS_REPORT.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)

print(report_text)
print("\n✓ Report saved to: INSIGHTS_REPORT.txt")
