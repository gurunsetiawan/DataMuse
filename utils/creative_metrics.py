import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class CreativeMetrics:
    """Calculate creative industry specific metrics and KPIs"""
    
    def __init__(self):
        self.metric_definitions = {
            'engagement_rate': 'Percentage of audience that engaged with content',
            'reach': 'Total number of unique users who saw content',
            'impressions': 'Total number of times content was displayed',
            'click_through_rate': 'Percentage of users who clicked on content',
            'conversion_rate': 'Percentage of users who completed desired action',
            'virality_score': 'Measure of content sharing and organic reach',
            'audience_growth_rate': 'Rate of follower/subscriber growth',
            'content_efficiency': 'Performance per unit of content created'
        }
    
    def calculate_metrics(self, df):
        """Calculate comprehensive creative metrics"""
        metrics = {}
        
        # Basic engagement metrics
        if 'likes' in df.columns:
            metrics['total_likes'] = df['likes'].sum()
            metrics['avg_likes'] = df['likes'].mean()
        
        if 'shares' in df.columns:
            metrics['total_shares'] = df['shares'].sum()
            metrics['avg_shares'] = df['shares'].mean()
        
        if 'comments' in df.columns:
            metrics['total_comments'] = df['comments'].sum()
            metrics['avg_comments'] = df['comments'].mean()
        
        # Reach and impressions
        if 'reach' in df.columns:
            metrics['total_reach'] = df['reach'].sum()
            metrics['avg_reach'] = df['reach'].mean()
        
        if 'impressions' in df.columns:
            metrics['total_impressions'] = df['impressions'].sum()
            metrics['avg_impressions'] = df['impressions'].mean()
        
        # Calculated engagement rate
        if 'engagement_rate' in df.columns:
            metrics['engagement_rate'] = df['engagement_rate'].mean()
        elif self._can_calculate_engagement_rate(df):
            engagement_rate = self._calculate_engagement_rate(df)
            metrics['engagement_rate'] = engagement_rate.mean()
        
        # Click-through rate
        if 'click_through_rate' in df.columns:
            metrics['click_through_rate'] = df['click_through_rate'].mean()
        elif 'clicks' in df.columns and 'impressions' in df.columns:
            ctr = (df['clicks'] / df['impressions'] * 100).mean()
            metrics['click_through_rate'] = ctr
        
        # Conversion rate
        if 'conversions' in df.columns and 'clicks' in df.columns:
            conversion_rate = (df['conversions'] / df['clicks'] * 100).mean()
            metrics['conversion_rate'] = conversion_rate
        
        # Virality score
        if 'shares' in df.columns and 'reach' in df.columns:
            virality = (df['shares'] / df['reach'] * 100).mean()
            metrics['virality_score'] = virality
        
        # Time-based metrics
        date_cols = df.select_dtypes(include=['datetime64']).columns
        if len(date_cols) > 0:
            metrics.update(self._calculate_time_based_metrics(df, date_cols[0]))
        
        # Content performance distribution
        metrics.update(self._calculate_performance_distribution(df))
        
        return metrics
    
    def _can_calculate_engagement_rate(self, df):
        """Check if we can calculate engagement rate"""
        engagement_cols = ['likes', 'shares', 'comments']
        has_engagement = any(col in df.columns for col in engagement_cols)
        has_reach = 'reach' in df.columns or 'impressions' in df.columns
        return has_engagement and has_reach
    
    def _calculate_engagement_rate(self, df):
        """Calculate engagement rate from available metrics"""
        engagement = 0
        
        # Sum up engagement actions
        if 'likes' in df.columns:
            engagement += df['likes']
        if 'shares' in df.columns:
            engagement += df['shares']
        if 'comments' in df.columns:
            engagement += df['comments']
        
        # Use reach or impressions as denominator
        if 'reach' in df.columns:
            denominator = df['reach']
        elif 'impressions' in df.columns:
            denominator = df['impressions']
        else:
            return pd.Series([0] * len(df))
        
        # Avoid division by zero
        denominator = denominator.replace(0, np.nan)
        
        return (engagement / denominator * 100).fillna(0)
    
    def _calculate_time_based_metrics(self, df, date_col):
        """Calculate time-based performance metrics"""
        metrics = {}
        
        # Sort by date
        df_sorted = df.sort_values(date_col)
        
        # Growth metrics
        if 'reach' in df.columns:
            # Monthly reach growth
            monthly_reach = df_sorted.groupby(df_sorted[date_col].dt.to_period('M'))['reach'].sum()
            if len(monthly_reach) > 1:
                growth_rate = ((monthly_reach.iloc[-1] - monthly_reach.iloc[0]) / monthly_reach.iloc[0] * 100)
                metrics['reach_growth_rate'] = growth_rate
        
        # Content frequency
        total_days = (df_sorted[date_col].max() - df_sorted[date_col].min()).days
        if total_days > 0:
            metrics['posting_frequency'] = len(df) / total_days  # posts per day
        
        # Best performing time periods
        if 'hour' in df.columns and any(col in df.columns for col in ['likes', 'engagement', 'views']):
            metric_col = None
            for col in ['engagement', 'likes', 'views']:
                if col in df.columns:
                    metric_col = col
                    break
            
            if metric_col:
                hourly_performance = df.groupby('hour')[metric_col].mean()
                metrics['best_hour'] = hourly_performance.idxmax()
        
        if 'day_of_week' in df.columns and any(col in df.columns for col in ['likes', 'engagement', 'views']):
            metric_col = None
            for col in ['engagement', 'likes', 'views']:
                if col in df.columns:
                    metric_col = col
                    break
            
            if metric_col:
                daily_performance = df.groupby('day_of_week')[metric_col].mean()
                metrics['best_day'] = daily_performance.idxmax()
        
        return metrics
    
    def _calculate_performance_distribution(self, df):
        """Calculate performance distribution metrics"""
        metrics = {}
        
        # Find the primary performance metric
        performance_cols = ['engagement_rate', 'likes', 'views', 'reach']
        primary_metric = None
        
        for col in performance_cols:
            if col in df.columns:
                primary_metric = col
                break
        
        if primary_metric:
            values = df[primary_metric].dropna()
            
            # Performance quartiles
            metrics['top_quartile_threshold'] = values.quantile(0.75)
            metrics['median_performance'] = values.median()
            metrics['bottom_quartile_threshold'] = values.quantile(0.25)
            
            # High performers percentage
            high_performers = (values >= values.quantile(0.8)).sum()
            metrics['high_performers_pct'] = (high_performers / len(values) * 100)
            
            # Consistency (coefficient of variation)
            if values.mean() > 0:
                metrics['performance_consistency'] = 1 - (values.std() / values.mean())
            
        return metrics
    
    def get_benchmark_comparisons(self, metrics, industry='general'):
        """Compare metrics against industry benchmarks"""
        # Industry benchmarks (these would typically come from external sources)
        benchmarks = {
            'general': {
                'engagement_rate': 2.5,  # 2.5% average
                'click_through_rate': 1.0,  # 1% average
                'virality_score': 0.5  # 0.5% average
            },
            'social_media': {
                'engagement_rate': 1.8,  # Instagram average
                'click_through_rate': 0.9,
                'virality_score': 0.3
            },
            'video_content': {
                'engagement_rate': 3.2,  # YouTube average
                'click_through_rate': 2.1,
                'virality_score': 0.8
            }
        }
        
        if industry not in benchmarks:
            industry = 'general'
        
        comparisons = {}
        industry_benchmarks = benchmarks[industry]
        
        for metric, benchmark in industry_benchmarks.items():
            if metric in metrics:
                user_value = metrics[metric]
                difference = user_value - benchmark
                percentage_diff = (difference / benchmark * 100) if benchmark > 0 else 0
                
                comparisons[metric] = {
                    'user_value': user_value,
                    'benchmark': benchmark,
                    'difference': difference,
                    'percentage_difference': percentage_diff,
                    'performance': 'above' if percentage_diff > 0 else 'below'
                }
        
        return comparisons
    
    def calculate_content_roi(self, df):
        """Calculate return on investment for content"""
        roi_metrics = {}
        
        # If we have cost and conversion data
        if all(col in df.columns for col in ['cost', 'conversions', 'conversion_value']):
            total_cost = df['cost'].sum()
            total_revenue = (df['conversions'] * df['conversion_value']).sum()
            
            if total_cost > 0:
                roi_metrics['roi_percentage'] = ((total_revenue - total_cost) / total_cost * 100)
                roi_metrics['revenue_per_dollar'] = total_revenue / total_cost
        
        # Engagement ROI (engagement per unit of effort/cost)
        if 'engagement' in df.columns:
            total_engagement = df['engagement'].sum()
            content_count = len(df)
            roi_metrics['engagement_per_content'] = total_engagement / content_count
            
            if 'cost' in df.columns:
                total_cost = df['cost'].sum()
                if total_cost > 0:
                    roi_metrics['engagement_per_dollar'] = total_engagement / total_cost
        
        return roi_metrics
