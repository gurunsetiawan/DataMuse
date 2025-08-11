import pandas as pd
import numpy as np
import json
import streamlit as st
from datetime import datetime
import io

class DataProcessor:
    """Handles data loading, cleaning, and preprocessing"""
    
    def __init__(self):
        self.supported_formats = ['csv', 'json', 'xlsx', 'xls']
    
    def load_data(self, uploaded_file):
        """Load data from uploaded file"""
        file_extension = uploaded_file.name.split('.')[-1].lower()
        
        if file_extension == 'csv':
            return pd.read_csv(uploaded_file)
        elif file_extension == 'json':
            data = json.load(uploaded_file)
            if isinstance(data, list):
                return pd.DataFrame(data)
            else:
                # Handle nested JSON
                return pd.json_normalize(data)
        elif file_extension in ['xlsx', 'xls']:
            return pd.read_excel(uploaded_file)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def preprocess_data(self, df):
        """Clean and preprocess the data"""
        processed_df = df.copy()
        
        # Convert date columns
        processed_df = self._convert_date_columns(processed_df)
        
        # Handle missing values
        processed_df = self._handle_missing_values(processed_df)
        
        # Standardize column names
        processed_df = self._standardize_columns(processed_df)
        
        # Extract creative metrics if possible
        processed_df = self._extract_creative_metrics(processed_df)
        
        return processed_df
    
    def _convert_date_columns(self, df):
        """Convert potential date columns to datetime"""
        date_columns = []
        
        for col in df.columns:
            if any(keyword in col.lower() for keyword in ['date', 'time', 'created', 'updated', 'posted']):
                try:
                    df[col] = pd.to_datetime(df[col])
                    date_columns.append(col)
                except:
                    continue
        
        # Try to infer date columns from data
        for col in df.columns:
            if df[col].dtype == 'object' and col not in date_columns:
                sample_values = df[col].dropna().head(5).astype(str)
                if any(self._looks_like_date(val) for val in sample_values):
                    try:
                        df[col] = pd.to_datetime(df[col])
                        date_columns.append(col)
                    except:
                        continue
        
        return df
    
    def _looks_like_date(self, value):
        """Check if a string looks like a date"""
        date_indicators = ['-', '/', ':', 'T', 'Z']
        return any(indicator in str(value) for indicator in date_indicators) and len(str(value)) > 8
    
    def _handle_missing_values(self, df):
        """Handle missing values appropriately"""
        # For numeric columns, fill with median
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df[col].isnull().sum() > 0:
                df[col].fillna(df[col].median(), inplace=True)
        
        # For categorical columns, fill with mode or 'Unknown'
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df[col].isnull().sum() > 0:
                mode_val = df[col].mode()
                if len(mode_val) > 0:
                    df[col].fillna(mode_val[0], inplace=True)
                else:
                    df[col].fillna('Unknown', inplace=True)
        
        return df
    
    def _standardize_columns(self, df):
        """Standardize column names for easier processing"""
        # Create mapping of common creative metrics
        column_mapping = {
            # Engagement metrics
            'likes': 'likes',
            'like': 'likes',
            'reactions': 'likes',
            'shares': 'shares',
            'share': 'shares',
            'comments': 'comments',
            'comment': 'comments',
            'engagement': 'engagement',
            'engagements': 'engagement',
            
            # Reach and impressions
            'reach': 'reach',
            'impressions': 'impressions',
            'impression': 'impressions',
            'views': 'views',
            'view': 'views',
            'view_count': 'views',
            
            # Conversion metrics
            'clicks': 'clicks',
            'click': 'clicks',
            'clickthrough': 'clicks',
            'ctr': 'click_through_rate',
            'conversion': 'conversions',
            'conversions': 'conversions',
            
            # Time-based
            'timestamp': 'timestamp',
            'created_at': 'created_at',
            'published_at': 'published_at',
            'date': 'date',
            
            # Content
            'content_type': 'content_type',
            'type': 'content_type',
            'category': 'category',
            'title': 'title',
            'description': 'description'
        }
        
        # Apply mapping
        new_columns = {}
        for col in df.columns:
            col_lower = col.lower().strip()
            if col_lower in column_mapping:
                new_columns[col] = column_mapping[col_lower]
        
        df.rename(columns=new_columns, inplace=True)
        
        return df
    
    def _extract_creative_metrics(self, df):
        """Extract or calculate creative-specific metrics"""
        # Calculate engagement rate if possible
        if all(col in df.columns for col in ['likes', 'shares', 'comments', 'reach']):
            df['engagement_rate'] = ((df['likes'] + df['shares'] + df['comments']) / df['reach'] * 100).round(2)
        
        # Calculate click-through rate if possible
        if all(col in df.columns for col in ['clicks', 'impressions']):
            df['click_through_rate'] = (df['clicks'] / df['impressions'] * 100).round(2)
        
        # Extract time features if date column exists
        date_cols = df.select_dtypes(include=['datetime64']).columns
        if len(date_cols) > 0:
            date_col = date_cols[0]
            df['hour'] = df[date_col].dt.hour
            df['day_of_week'] = df[date_col].dt.day_name()
            df['month'] = df[date_col].dt.month_name()
            df['is_weekend'] = df[date_col].dt.weekday >= 5
        
        return df
    
    def get_data_summary(self, df):
        """Get summary statistics for the data"""
        summary = {
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'numeric_columns': len(df.select_dtypes(include=[np.number]).columns),
            'categorical_columns': len(df.select_dtypes(include=['object']).columns),
            'date_columns': len(df.select_dtypes(include=['datetime64']).columns),
            'missing_values': df.isnull().sum().sum(),
            'memory_usage': df.memory_usage(deep=True).sum() / 1024**2  # MB
        }
        
        return summary
