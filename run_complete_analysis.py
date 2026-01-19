"""
Master Script: Run Complete Analysis Pipeline
This script executes all analysis steps in sequence
"""

import subprocess
import sys
import os
from datetime import datetime

print("="*80)
print("TRADER BEHAVIOR & MARKET SENTIMENT ANALYSIS")
print("Complete Analysis Pipeline")
print("="*80)
print(f"\nStarted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

# Check if data files exist
if not os.path.exists('fear_greed_index.csv'):
    print("❌ ERROR: fear_greed_index.csv not found!")
    sys.exit(1)

if not os.path.exists('historical_data.csv'):
    print("❌ ERROR: historical_data.csv not found!")
    sys.exit(1)

print("✓ Data files found\n")

# Step 1: Basic Analysis
print("="*80)
print("STEP 1: Running Basic Analysis...")
print("="*80)
try:
    subprocess.run([sys.executable, 'trader_sentiment_analysis.py'], check=True)
    print("\n✓ Basic analysis completed\n")
except Exception as e:
    print(f"❌ Error in basic analysis: {e}\n")

# Step 2: Detailed Analysis
print("="*80)
print("STEP 2: Running Detailed Analysis...")
print("="*80)
try:
    subprocess.run([sys.executable, 'detailed_analysis.py'], check=True)
    print("\n✓ Detailed analysis completed\n")
except Exception as e:
    print(f"❌ Error in detailed analysis: {e}\n")

# Step 3: Generate Visualizations
print("="*80)
print("STEP 3: Generating Visualizations...")
print("="*80)
try:
    subprocess.run([sys.executable, 'visualizations.py'], check=True)
    print("\n✓ Visualizations generated\n")
except Exception as e:
    print(f"❌ Error generating visualizations: {e}\n")

# Step 4: Generate Insights Report
print("="*80)
print("STEP 4: Generating Insights Report...")
print("="*80)
try:
    subprocess.run([sys.executable, 'generate_insights_report.py'], check=True)
    print("\n✓ Insights report generated\n")
except Exception as e:
    print(f"❌ Error generating report: {e}\n")

# Summary
print("="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print(f"\nCompleted: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("\nGenerated Files:")
print("  📊 INSIGHTS_REPORT.txt - Comprehensive insights and recommendations")
print("  📈 sentiment_overview.png - Sentiment distribution visualizations")
print("  📈 pnl_by_sentiment.png - Performance by sentiment charts")
print("  📈 trading_behavior.png - Trading behavior analysis")
print("  📈 temporal_patterns.png - Time-based patterns")
print("  📈 coin_performance.png - Asset-specific performance")
print("\nNext Steps:")
print("  1. Review INSIGHTS_REPORT.txt for key findings")
print("  2. Examine visualizations for patterns")
print("  3. Open complete_analysis.ipynb for interactive exploration")
print("\n" + "="*80)
