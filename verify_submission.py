"""
Submission Verification Script
Checks that all required files are present and analysis is complete
"""

import os
import sys

print("="*80)
print("SUBMISSION VERIFICATION")
print("="*80)
print()

# Required files
required_files = {
    'Data Files': [
        'fear_greed_index.csv',
        'historical_data.csv'
    ],
    'Analysis Scripts': [
        'trader_sentiment_analysis.py',
        'detailed_analysis.py',
        'visualizations.py',
        'generate_insights_report.py',
        'run_complete_analysis.py'
    ],
    'Interactive': [
        'complete_analysis.ipynb'
    ],
    'Documentation': [
        'README.md',
        'SUBMISSION_GUIDE.md',
        'ASSIGNMENT_SUMMARY.md',
        'QUICK_START.md',
        'INDEX.md'
    ],
    'Generated Outputs': [
        'INSIGHTS_REPORT.txt',
        'sentiment_overview.png',
        'pnl_by_sentiment.png',
        'trading_behavior.png',
        'temporal_patterns.png',
        'coin_performance.png'
    ]
}

all_present = True
missing_files = []

for category, files in required_files.items():
    print(f"{category}:")
    for file in files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - MISSING")
            all_present = False
            missing_files.append(file)
    print()

print("="*80)

if all_present:
    print("✅ ALL FILES PRESENT - READY FOR SUBMISSION!")
    print()
    print("Next Steps:")
    print("1. Review INSIGHTS_REPORT.txt")
    print("2. Check all PNG visualizations")
    print("3. Read SUBMISSION_GUIDE.md")
    print("4. Prepare submission email")
    print("5. Submit to hiring team")
else:
    print("❌ MISSING FILES DETECTED")
    print()
    print("Missing files:")
    for file in missing_files:
        print(f"  - {file}")
    print()
    if 'INSIGHTS_REPORT.txt' in missing_files or any('.png' in f for f in missing_files):
        print("💡 Tip: Run 'python run_complete_analysis.py' to generate outputs")
    sys.exit(1)

print()
print("="*80)
print("VERIFICATION COMPLETE")
print("="*80)
