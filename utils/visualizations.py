import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime

def create_visualizations(df):
    """Create a comprehensive set of visualizations for creative data"""
    charts = {}
    
    # Get column types
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    date_cols = df.select_dtypes(include=['datetime64']).columns.tolist()
    
    # 1. Time series charts (if date columns exist)
    if date_cols and numeric_cols:
        date_col = date_cols[0]
        
        # Engagement over time
        if any(col in df.columns for col in ['engagement', 'engagement_rate', 'likes']):
            engagement_col = None
            for col in ['engagement_rate', 'engagement', 'likes']:
                if col in df.columns:
                    engagement_col = col
                    break
            
            if engagement_col:
                charts['Engagement_Trend'] = create_time_series_chart(df, date_col, engagement_col, "Engagement Over Time")
        
        # Performance metrics over time
        performance_metrics = ['views', 'reach', 'impressions', 'clicks']
        available_performance = [col for col in performance_metrics if col in df.columns]
        
        if available_performance:
            charts['Performance_Trend'] = create_multi_line_chart(df, date_col, available_performance, "Performance Metrics Over Time")
    
    # 2. Distribution charts
    if numeric_cols:
        # Engagement rate distribution
        if 'engagement_rate' in df.columns:
            charts['Engagement_Distribution'] = create_histogram(df, 'engagement_rate', "Engagement Rate Distribution")
        
        # Performance metrics distribution
        key_metrics = ['likes', 'shares', 'comments', 'views']
        available_metrics = [col for col in key_metrics if col in df.columns]
        
        if available_metrics:
            charts['Metrics_Distribution'] = create_box_plot(df, available_metrics, "Metrics Distribution")
    
    # 3. Categorical analysis
    if categorical_cols:
        # Content type performance
        if 'content_type' in df.columns and any(col in df.columns for col in ['likes', 'engagement', 'views']):
            metric_col = None
            for col in ['engagement', 'likes', 'views']:
                if col in df.columns:
                    metric_col = col
                    break
            
            if metric_col:
                charts['Content_Performance'] = create_bar_chart(df, 'content_type', metric_col, "Performance by Content Type")
        
        # Category breakdown
        category_cols = [col for col in ['category', 'type', 'platform'] if col in df.columns]
        if category_cols and numeric_cols:
            cat_col = category_cols[0]
            metric_col = numeric_cols[0]
            charts['Category_Breakdown'] = create_pie_chart(df, cat_col, "Content Category Breakdown")
    
    # 4. Correlation analysis
    if len(numeric_cols) >= 2:
        charts['Correlation_Matrix'] = create_correlation_heatmap(df, numeric_cols, "Metrics Correlation")
    
    # 5. Time-based patterns
    if date_cols:
        date_col = date_cols[0]
        
        # Day of week analysis
        if 'day_of_week' in df.columns and numeric_cols:
            metric_col = numeric_cols[0]
            charts['Day_of_Week_Performance'] = create_day_of_week_chart(df, metric_col, "Performance by Day of Week")
        
        # Hour analysis
        if 'hour' in df.columns and numeric_cols:
            metric_col = numeric_cols[0]
            charts['Hourly_Performance'] = create_hourly_chart(df, metric_col, "Performance by Hour")
    
    # 6. Scatter plots for relationships
    if len(numeric_cols) >= 2:
        # Engagement vs Reach
        if 'engagement' in df.columns and 'reach' in df.columns:
            charts['Engagement_vs_Reach'] = create_scatter_plot(df, 'reach', 'engagement', "Engagement vs Reach")
        
        # Views vs Engagement
        elif 'views' in df.columns and any(col in df.columns for col in ['likes', 'engagement']):
            engagement_col = 'engagement' if 'engagement' in df.columns else 'likes'
            charts['Views_vs_Engagement'] = create_scatter_plot(df, 'views', engagement_col, "Views vs Engagement")
    
    # Remove any empty charts
    charts = {k: v for k, v in charts.items() if v is not None}
    
    return charts

def create_time_series_chart(df, date_col, metric_col, title):
    """Create a time series line chart"""
    try:
        # Group by date and aggregate
        daily_data = df.groupby(df[date_col].dt.date)[metric_col].mean().reset_index()
        
        fig = px.line(daily_data, x=date_col, y=metric_col, title=title)
        fig.update_layout(
            xaxis_title="Date",
            yaxis_title=metric_col.replace('_', ' ').title(),
            hovermode='x unified'
        )
        return fig
    except:
        return None

def create_multi_line_chart(df, date_col, metric_cols, title):
    """Create a multi-line time series chart"""
    try:
        daily_data = df.groupby(df[date_col].dt.date)[metric_cols].mean().reset_index()
        
        fig = go.Figure()
        
        for col in metric_cols:
            fig.add_trace(go.Scatter(
                x=daily_data[date_col],
                y=daily_data[col],
                mode='lines+markers',
                name=col.replace('_', ' ').title(),
                line=dict(width=2)
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title="Date",
            yaxis_title="Value",
            hovermode='x unified',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        return fig
    except:
        return None

def create_histogram(df, col, title):
    """Create a histogram"""
    try:
        fig = px.histogram(df, x=col, nbins=30, title=title)
        fig.update_layout(
            xaxis_title=col.replace('_', ' ').title(),
            yaxis_title="Count",
            showlegend=False
        )
        return fig
    except:
        return None

def create_box_plot(df, cols, title):
    """Create a box plot for multiple metrics"""
    try:
        # Normalize data for better comparison
        plot_data = []
        for col in cols:
            plot_data.extend([{
                'Metric': col.replace('_', ' ').title(),
                'Value': val
            } for val in df[col].dropna()])
        
        plot_df = pd.DataFrame(plot_data)
        fig = px.box(plot_df, x='Metric', y='Value', title=title)
        fig.update_layout(xaxis_title="Metrics", yaxis_title="Value")
        return fig
    except:
        return None

def create_bar_chart(df, cat_col, metric_col, title):
    """Create a bar chart"""
    try:
        grouped = df.groupby(cat_col)[metric_col].mean().sort_values(ascending=False)
        
        fig = px.bar(
            x=grouped.index,
            y=grouped.values,
            title=title,
            labels={'x': cat_col.replace('_', ' ').title(), 'y': metric_col.replace('_', ' ').title()}
        )
        return fig
    except:
        return None

def create_pie_chart(df, col, title):
    """Create a pie chart"""
    try:
        value_counts = df[col].value_counts()
        
        fig = px.pie(
            values=value_counts.values,
            names=value_counts.index,
            title=title
        )
        return fig
    except:
        return None

def create_correlation_heatmap(df, cols, title):
    """Create a correlation heatmap"""
    try:
        correlation_matrix = df[cols].corr()
        
        fig = px.imshow(
            correlation_matrix,
            x=correlation_matrix.columns,
            y=correlation_matrix.columns,
            color_continuous_scale='RdBu',
            aspect="auto",
            title=title
        )
        
        # Add correlation values as text
        fig.update_traces(
            text=np.around(correlation_matrix.values, decimals=2),
            texttemplate="%{text}",
            textfont={"size": 10}
        )
        
        return fig
    except:
        return None

def create_scatter_plot(df, x_col, y_col, title):
    """Create a scatter plot"""
    try:
        fig = px.scatter(
            df, x=x_col, y=y_col,
            title=title,
            trendline="ols"
        )
        
        fig.update_layout(
            xaxis_title=x_col.replace('_', ' ').title(),
            yaxis_title=y_col.replace('_', ' ').title()
        )
        return fig
    except:
        return None

def create_day_of_week_chart(df, metric_col, title):
    """Create day of week performance chart"""
    try:
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        
        day_data = df.groupby('day_of_week')[metric_col].mean().reindex(day_order)
        
        fig = px.bar(
            x=day_data.index,
            y=day_data.values,
            title=title
        )
        
        fig.update_layout(
            xaxis_title="Day of Week",
            yaxis_title=metric_col.replace('_', ' ').title()
        )
        return fig
    except:
        return None

def create_hourly_chart(df, metric_col, title):
    """Create hourly performance chart"""
    try:
        hourly_data = df.groupby('hour')[metric_col].mean()
        
        fig = px.line(
            x=hourly_data.index,
            y=hourly_data.values,
            title=title,
            markers=True
        )
        
        fig.update_layout(
            xaxis_title="Hour of Day",
            yaxis_title=metric_col.replace('_', ' ').title(),
            xaxis=dict(tickmode='linear', tick0=0, dtick=2)
        )
        return fig
    except:
        return None
