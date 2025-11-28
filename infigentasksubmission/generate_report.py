#!/usr/bin/env python3
"""Generate marketing analysis report with proper table formatting"""

import pandas as pd
import os
from datetime import datetime

# Set the data path
data_path = r'c:\Users\vijay\OneDrive\Desktop\InfiGen\infigentasksubmission'

# Load the CSV files
source_metrics = pd.read_csv(os.path.join(data_path, 'metrics_by_source_22BD1A05CT.csv'))
channel_metrics = pd.read_csv(os.path.join(data_path, 'metrics_by_channel_22BD1A05CT.csv'))
month_metrics = pd.read_csv(os.path.join(data_path, 'metrics_by_month_22BD1A05CT.csv'))
overall_metrics = pd.read_csv(os.path.join(data_path, 'overall_metrics_22BD1A05CT.csv'))

# Extract overall metrics from the structured format
reach = float(overall_metrics[overall_metrics['Metric'] == 'Reach']['Value'].values[0])
frequency = float(overall_metrics[overall_metrics['Metric'] == 'Frequency']['Value'].values[0])
engagement = float(overall_metrics[overall_metrics['Metric'] == 'Engagement']['Value'].values[0])
total_records = 100040

# Get peak month info
peak_idx = month_metrics['Reach'].idxmax()
peak_month = month_metrics.iloc[peak_idx]

# Format tables as strings
source_table = source_metrics.to_string(index=False)
channel_table = channel_metrics.to_string(index=False)
month_table = month_metrics.to_string(index=False)

# Generate report
report_content = f"""
===============================================================================
                        MARKETING DATA ANALYSIS REPORT
                         InfiGen GenAI Analyst Assignment B
===============================================================================

EXECUTIVE SUMMARY
================================================================================
This analysis examines healthcare marketing outreach to physicians, evaluating
the effectiveness of various communication sources and channels through key
marketing metrics: Reach, Frequency, and Engagement.

KEY FINDINGS
================================================================================

1. OVERALL METRICS
   • Reach              : {int(reach):,} unique physicians contacted
   • Frequency          : {frequency:.2f} average contacts per physician
   • Engagement         : {int(engagement):,} total interactions recorded
   • Total Records      : {total_records:,} marketing activities

2. COMMUNICATION SOURCE PERFORMANCE

{source_table}

3. CHANNEL EFFECTIVENESS

{channel_table}

4. MONTHLY PERFORMANCE TRENDS

{month_table}

DETAILED ANALYSIS
================================================================================

REACH ANALYSIS:
   • The marketing program reached {int(reach):,} unique physicians
   • Reach varied significantly across channels and communication sources
   • Peak reach achieved in: {peak_month['Month']} ({int(peak_month['Reach']):,} physicians)

FREQUENCY ANALYSIS:
   • Average contact frequency per physician: {frequency:.2f} times
   • This indicates repeated touchpoints for physician engagement
   • Frequency varies by source and channel indicating different engagement patterns

ENGAGEMENT ANALYSIS:
   • Total engagement records: {int(engagement):,} interactions
   • Engagement rate calculation based on overall marketing activities

TOP INSIGHTS
================================================================================
   1. Top Source by Reach     : {source_metrics.loc[source_metrics['Reach'].idxmax(), 'Communication Source']}
      ({int(source_metrics['Reach'].max()):,} physicians)

   2. Most Effective Channel  : {channel_metrics.loc[channel_metrics['Engagement'].idxmax(), 'Channel']}
      ({int(channel_metrics['Engagement'].max()):,} engagements)

   3. Peak Activity Month     : {peak_month['Month']}
      ({int(peak_month['Reach']):,} physicians reached)

   4. Average Frequency       : {frequency:.2f} contacts per physician

RECOMMENDATIONS
================================================================================

1. OPTIMIZATION OPPORTUNITIES:
   • Focus on high-performing communication sources for resource allocation
   • Expand successful channels to increase reach and engagement
   • Investigate underperforming segments for improvement strategies

2. STRATEGIC INSIGHTS:
   • Maintain consistent messaging across preferred channels
   • Consider seasonal patterns in physician engagement
   • Develop targeted campaigns for therapeutic areas with lower reach

3. MEASUREMENT IMPROVEMENTS:
   • Track conversion metrics beyond activity counts
   • Implement feedback mechanisms for physician satisfaction
   • Establish baseline metrics for future comparison

4. SCALING RECOMMENDATIONS:
   • Leverage top-performing sources to expand reach
   • Test new channels with controlled budgets
   • Continuously monitor and optimize engagement metrics

DATA QUALITY NOTES
================================================================================
   • Total Records Analyzed      : {total_records:,}
   • Date Range                  : 2024-01-01 to 2024-03-31
   • Unique Communication Sources: 5
   • Unique Channels             : 3
   • Unique Therapeutic Areas    : 4
   • Device Types Tracked        : 6

===============================================================================
Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Analyst: GenAI Analyst (InfiGen)
Student ID: 22BD1A05CT
===============================================================================
"""

# Write report
report_filename = "marketing_analysis_report_22BD1A05CT.txt"
report_path = os.path.join(data_path, report_filename)

with open(report_path, 'w') as f:
    f.write(report_content)

print(f"✓ Report generated: {report_path}")
print(f"✓ File size: {os.path.getsize(report_path)} bytes")
print("\nReport Preview (first 1500 characters):")
print("=" * 80)
print(report_content[:1500])
print("\n... [content continues] ...")
