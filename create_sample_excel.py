import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Load the CSV data and save as Excel
df = pd.read_csv('sample_creative_data.csv')

# Create multiple sheets for the Excel file
with pd.ExcelWriter('sample_creative_portfolio.xlsx', engine='openpyxl') as writer:
    # Main content performance sheet
    df.to_excel(writer, sheet_name='Content Performance', index=False)
    
    # Create campaign summary sheet
    campaign_summary = df.groupby('content_type').agg({
        'reach': ['sum', 'mean'],
        'engagement': ['sum', 'mean'],
        'engagement_rate': 'mean',
        'click_through_rate': 'mean',
        'conversions': 'sum'
    }).round(2)
    
    campaign_summary.columns = ['Total Reach', 'Avg Reach', 'Total Engagement', 
                               'Avg Engagement', 'Avg Engagement Rate', 'Avg CTR', 'Total Conversions']
    campaign_summary.to_excel(writer, sheet_name='Campaign Summary')
    
    # Monthly performance trends
    df['month'] = pd.to_datetime(df['date']).dt.strftime('%Y-%m')
    monthly_trends = df.groupby('month').agg({
        'reach': 'sum',
        'engagement': 'sum',
        'engagement_rate': 'mean',
        'conversions': 'sum'
    }).round(2)
    monthly_trends.to_excel(writer, sheet_name='Monthly Trends')

print("Created sample_creative_portfolio.xlsx with multiple sheets")