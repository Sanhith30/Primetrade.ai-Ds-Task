# Quick Start Guide

## 🚀 Run Analysis in 3 Steps

### Step 1: Verify Data Files
```bash
# Make sure these files are in the directory:
# - fear_greed_index.csv
# - historical_data.csv
```

### Step 2: Run Complete Analysis
```bash
python run_complete_analysis.py
```

### Step 3: Review Results
- Open `INSIGHTS_REPORT.txt` for findings
- View `*.png` files for visualizations

---

## 📁 File Structure

```
├── Data Files
│   ├── fear_greed_index.csv          # Sentiment data
│   └── historical_data.csv           # Trading data
│
├── Analysis Scripts
│   ├── trader_sentiment_analysis.py  # Basic exploration
│   ├── detailed_analysis.py          # Deep analysis
│   ├── visualizations.py             # Chart generation
│   ├── generate_insights_report.py   # Report creation
│   └── run_complete_analysis.py      # Master script
│
├── Interactive
│   └── complete_analysis.ipynb       # Jupyter notebook
│
├── Documentation
│   ├── README.md                     # Main documentation
│   ├── SUBMISSION_GUIDE.md           # How to submit
│   ├── ASSIGNMENT_SUMMARY.md         # Summary
│   └── QUICK_START.md                # This file
│
└── Generated Outputs (after running)
    ├── INSIGHTS_REPORT.txt           # Key findings
    ├── sentiment_overview.png        # Charts
    ├── pnl_by_sentiment.png
    ├── trading_behavior.png
    ├── temporal_patterns.png
    └── coin_performance.png
```

---

## 💻 Individual Script Usage

### Basic Analysis
```bash
python trader_sentiment_analysis.py
```
**Output**: Console statistics and overview

### Detailed Analysis
```bash
python detailed_analysis.py
```
**Output**: Comprehensive console analysis

### Generate Visualizations
```bash
python visualizations.py
```
**Output**: 5 PNG chart files

### Generate Report
```bash
python generate_insights_report.py
```
**Output**: INSIGHTS_REPORT.txt

---

## 📊 Expected Runtime

- **Complete Analysis**: ~20-30 seconds
- **Individual Scripts**: ~5-10 seconds each
- **Jupyter Notebook**: Interactive (varies)

---

## 🔍 Key Findings at a Glance

### Performance by Sentiment
| Sentiment | Avg PnL | Win Rate | Trades |
|-----------|---------|----------|--------|
| Greed | $167.21 | 84.94% | 19,075 |
| Fear | $103.82 | 86.12% | 64,536 |
| Neutral | $56.45 | 80.55% | 2,812 |
| Extreme Greed | $40.85 | 78.76% | 4,332 |

### Top Performing Assets
1. **@107**: $2.78M total PnL
2. **HYPE**: $1.95M total PnL
3. **SOL**: $1.64M total PnL
4. **ETH**: $1.32M total PnL
5. **BTC**: $868K total PnL

### Best Trading Times
- **Most Profitable**: 3:00 UTC ($171.55 avg)
- **Most Active**: 21:00 UTC (133,871 trades)

---

## 🎯 Top 3 Insights

1. **Greed is Good**: Traders perform best during "Greed" sentiment, not extremes
2. **Timing Matters**: 3:00 UTC shows 65% higher profitability than average
3. **Fear Wins**: Highest win rate (86%) occurs during "Fear" conditions

---

## 📧 Quick Submission Checklist

- [ ] Run `python run_complete_analysis.py`
- [ ] Verify all PNG files generated
- [ ] Review INSIGHTS_REPORT.txt
- [ ] Prepare email with subject: "Junior Data Scientist – Trader Behavior Insights"
- [ ] Attach all .py and .ipynb files
- [ ] Include README.md
- [ ] Send to: saami@bajarangs.com, nagasai@bajarangs.com, chetan@bajarangs.com
- [ ] CC: sonika@primetrade.ai

---

## 🆘 Troubleshooting

### Issue: "Module not found"
```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Issue: "File not found"
- Ensure `fear_greed_index.csv` and `historical_data.csv` are in the same directory

### Issue: Charts not displaying
- Charts are saved as PNG files, not displayed in console
- Look for `*.png` files in the directory

### Issue: Encoding errors
- All scripts now use UTF-8 encoding
- If issues persist, open files with UTF-8 compatible editor

---

## 📞 Need Help?

If you encounter any issues:
1. Check that all data files are present
2. Verify Python 3.x is installed
3. Ensure all required packages are installed
4. Review error messages carefully

---

## ✨ Pro Tips

1. **For Presentation**: Open visualizations in order:
   - sentiment_overview.png (context)
   - pnl_by_sentiment.png (main findings)
   - trading_behavior.png (patterns)
   - temporal_patterns.png (timing)
   - coin_performance.png (assets)

2. **For Interview Prep**: Focus on:
   - Why Greed outperforms Extreme Greed
   - The 3:00 UTC profitability anomaly
   - Risk-adjusted return insights

3. **For Deep Dive**: Use Jupyter notebook to:
   - Filter specific traders
   - Analyze specific time periods
   - Test custom hypotheses

---

**Ready to Go!** 🎉

Run the analysis and review the results. You have everything needed for a strong submission!
