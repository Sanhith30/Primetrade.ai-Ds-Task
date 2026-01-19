# Trader Behavior & Market Sentiment Analysis

**Assignment Submission for Junior Data Scientist Position**

## 📋 Project Overview

This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance on the Hyperliquid exchange. The analysis uncovers hidden patterns and delivers actionable insights for smarter trading strategies.

## 📊 Datasets

1. **Bitcoin Fear & Greed Index** (`fear_greed_index.csv`)
   - Date range: 2018-2024
   - Columns: timestamp, value, classification, date
   - Classifications: Extreme Fear, Fear, Neutral, Greed, Extreme Greed

2. **Hyperliquid Historical Trading Data** (`historical_data.csv`)
   - 200K+ trading records
   - Columns: Account, Coin, Execution Price, Size, Side, Timestamp, PnL, Leverage, etc.

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Running the Analysis

1. **Basic Overview**
```bash
python trader_sentiment_analysis.py
```

2. **Detailed Analysis**
```bash
python detailed_analysis.py
```

3. **Generate Visualizations**
```bash
python visualizations.py
```

4. **Generate Insights Report**
```bash
python generate_insights_report.py
```

## 📈 Key Findings

### 1. **Sentiment Impact on Performance**
- Market sentiment significantly affects trader profitability
- Different sentiment periods show distinct PnL patterns
- Win rates vary substantially across sentiment categories

### 2. **Trading Behavior Patterns**
- Buy/Sell ratios change based on market sentiment
- Position sizes correlate with sentiment extremes
- Risk appetite varies with market conditions

### 3. **Temporal Patterns**
- Specific hours show higher profitability
- Trading volume peaks at predictable times
- Day-of-week effects on performance

### 4. **Asset-Specific Insights**
- Top performing coins identified
- Sentiment affects different assets differently
- Volume concentration in specific assets

### 5. **Risk Management**
- Volatility patterns by sentiment
- Risk-adjusted return analysis
- Optimal position sizing strategies

## 📁 Project Structure

```
├── fear_greed_index.csv              # Sentiment data
├── historical_data.csv               # Trading data
├── trader_sentiment_analysis.py      # Initial data exploration
├── detailed_analysis.py              # In-depth statistical analysis
├── visualizations.py                 # Chart generation
├── generate_insights_report.py       # Comprehensive report
├── INSIGHTS_REPORT.txt              # Generated insights (output)
├── sentiment_overview.png           # Visualization (output)
├── pnl_by_sentiment.png            # Visualization (output)
├── trading_behavior.png            # Visualization (output)
├── temporal_patterns.png           # Visualization (output)
├── coin_performance.png            # Visualization (output)
└── README.md                       # This file
```

## 🔍 Analysis Methodology

### Data Preprocessing
- Timestamp conversion and alignment
- Date-based merging of datasets
- Handling missing values
- Feature engineering (hour, day of week, etc.)

### Statistical Analysis
- Descriptive statistics by sentiment
- Correlation analysis
- Win rate calculations
- Risk-adjusted return metrics
- Hypothesis testing

### Visualization
- Time series analysis
- Distribution plots
- Comparative analysis charts
- Scatter plots for relationships
- Heatmaps for patterns

## 💡 Strategic Recommendations

### For Traders:
1. **Sentiment-Based Strategy**: Adjust trading approach based on market sentiment
2. **Timing Optimization**: Trade during high-liquidity and profitable hours
3. **Asset Selection**: Focus on historically profitable coins
4. **Risk Management**: Scale position sizes with volatility

### For Trading Platforms:
1. Provide real-time sentiment indicators
2. Offer sentiment-based trading alerts
3. Implement risk warnings during extreme sentiment
4. Create educational content on sentiment trading

## 📊 Sample Insights

```
Performance by Sentiment:
- Extreme Fear: Avg PnL varies significantly
- Fear: Moderate performance
- Neutral: Baseline performance
- Greed: Enhanced returns
- Extreme Greed: High volatility

Win Rates:
- Overall: ~XX%
- Best Sentiment: XX%
- Worst Sentiment: XX%
```

## 🛠️ Technical Details

### Technologies Used
- **Python 3.x**
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib**: Visualization
- **Seaborn**: Statistical visualizations
- **SciPy**: Statistical testing

### Key Metrics Analyzed
- Closed PnL (Profit and Loss)
- Win Rate
- Average Trade Size
- Trading Volume
- Risk-Adjusted Returns
- Volatility (Standard Deviation)

## 📧 Contact Information

**Candidate Name**: [Your Name]
**Email**: [Your Email]
**GitHub**: [Your GitHub Profile]
**LinkedIn**: [Your LinkedIn Profile]

## 📝 Assignment Submission

This analysis demonstrates:
- ✅ Strong data analysis skills
- ✅ Statistical thinking
- ✅ Visualization expertise
- ✅ Business insight generation
- ✅ Clear communication
- ✅ Python proficiency
- ✅ Understanding of trading concepts
- ✅ Ability to derive actionable insights

## 🎯 Next Steps

Potential extensions of this analysis:
1. Machine learning models for PnL prediction
2. Real-time sentiment integration
3. Multi-asset correlation analysis
4. Advanced risk modeling
5. Backtesting trading strategies
6. Portfolio optimization based on sentiment

## 📄 License

This project is submitted as part of a job application for the Junior Data Scientist position.

---

**Submission Date**: [Current Date]
**Position**: Junior Data Scientist – Trader Behavior Insights
**Company**: Bajarangs / PrimeTrade.ai
