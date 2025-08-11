import json
import os
import pandas as pd
import numpy as np
from openai import OpenAI
from datetime import datetime, timedelta

class AIInsights:
    """Handles AI-powered insights generation using OpenAI"""
    
    def __init__(self):
        # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
        # do not change this unless explicitly requested by the user
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "default_key"))
        self.model = "gpt-4o"
    
    def generate_insights(self, df, data_type, analysis_options):
        """Generate AI-powered insights from the data"""
        # Prepare data summary for AI
        data_summary = self._prepare_data_summary(df)
        
        prompt = f"""
        Analyze the following creative data and provide actionable insights.
        
        Data Type: {data_type}
        Analysis Focus: {', '.join(analysis_options)}
        
        Data Summary:
        {data_summary}
        
        Please provide insights in the following JSON format:
        {{
            "key_findings": ["finding1", "finding2", "finding3"],
            "trends": ["trend1", "trend2", "trend3"],
            "recommendations": ["rec1", "rec2", "rec3"],
            "performance_insights": ["insight1", "insight2"],
            "opportunities": ["opp1", "opp2"]
        }}
        
        Focus on creative industry metrics like engagement rates, content performance,
        audience behavior, and growth opportunities. Be specific and actionable.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert data analyst specializing in creative industries and digital marketing analytics."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
        
        except Exception as e:
            return {
                "key_findings": [f"Error generating insights: {str(e)}"],
                "trends": ["Unable to analyze trends at this time"],
                "recommendations": ["Please check your OpenAI API configuration"],
                "performance_insights": ["Data analysis unavailable"],
                "opportunities": ["Insights generation failed"]
            }
    
    def process_natural_query(self, df, query):
        """Process natural language queries about the data"""
        data_context = self._prepare_data_context(df)
        
        prompt = f"""
        Based on the following dataset, answer this question: "{query}"
        
        Dataset Context:
        {data_context}
        
        Provide your response in JSON format:
        {{
            "answer": "detailed answer to the question",
            "data_insights": ["specific insight from data", "another insight"],
            "visualization_suggestion": "suggested chart type and variables"
        }}
        
        Be specific and reference actual data patterns where possible.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a data analyst helping creatives understand their data through natural language queries."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            return json.loads(response.choices[0].message.content)
        
        except Exception as e:
            return {
                "answer": f"I encountered an error processing your query: {str(e)}",
                "data_insights": ["Unable to analyze data at this time"],
                "visualization_suggestion": "Please check your API configuration"
            }
    
    def generate_report(self, df, report_type, date_range):
        """Generate comprehensive reports"""
        data_summary = self._prepare_data_summary(df)
        
        prompt = f"""
        Generate a {report_type} report for the following creative data.
        Time Period: {date_range}
        
        Data Summary:
        {data_summary}
        
        Provide the report in JSON format:
        {{
            "summary": "executive summary of key points",
            "sections": {{
                "performance_overview": "detailed performance analysis",
                "key_metrics": "important metrics and KPIs",
                "trends_analysis": "trend identification and analysis",
                "recommendations": "actionable recommendations",
                "next_steps": "suggested next steps"
            }}
        }}
        
        Make it professional and actionable for creative professionals.
        """
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a senior analytics consultant specializing in creative industry reporting."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            result = json.loads(response.choices[0].message.content)
            result['data_export'] = df  # Include data for CSV export
            
            return result
        
        except Exception as e:
            return {
                "summary": f"Report generation failed: {str(e)}",
                "sections": {
                    "error": "Unable to generate report at this time"
                }
            }
    
    def _prepare_data_summary(self, df):
        """Prepare a concise summary of the data for AI analysis"""
        summary_parts = []
        
        # Basic info
        summary_parts.append(f"Dataset: {len(df)} rows, {len(df.columns)} columns")
        
        # Column information
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if numeric_cols:
            summary_parts.append(f"Numeric columns: {', '.join(numeric_cols[:10])}")  # Limit to first 10
        
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        if categorical_cols:
            summary_parts.append(f"Categorical columns: {', '.join(categorical_cols[:10])}")
        
        # Date range if available
        date_cols = df.select_dtypes(include=['datetime64']).columns
        if len(date_cols) > 0:
            date_col = date_cols[0]
            min_date = df[date_col].min()
            max_date = df[date_col].max()
            summary_parts.append(f"Date range: {min_date.strftime('%Y-%m-%d')} to {max_date.strftime('%Y-%m-%d')}")
        
        # Key statistics for important metrics
        key_metrics = ['engagement_rate', 'click_through_rate', 'likes', 'shares', 'comments', 'views', 'reach']
        available_metrics = [col for col in key_metrics if col in df.columns]
        
        if available_metrics:
            summary_parts.append("Key metrics statistics:")
            for metric in available_metrics[:5]:  # Limit to top 5
                mean_val = df[metric].mean()
                summary_parts.append(f"  {metric}: mean={mean_val:.2f}, min={df[metric].min():.0f}, max={df[metric].max():.0f}")
        
        return "\n".join(summary_parts)
    
    def _prepare_data_context(self, df):
        """Prepare data context for natural language queries"""
        context_parts = []
        
        # Basic structure
        context_parts.append(f"Dataset has {len(df)} records with columns: {', '.join(df.columns.tolist())}")
        
        # Sample values for categorical columns
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols[:3]:  # Limit to first 3
            unique_vals = df[col].unique()[:5]  # First 5 unique values
            context_parts.append(f"{col} includes values like: {', '.join(map(str, unique_vals))}")
        
        # Numeric ranges
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols[:3]:  # Limit to first 3
            min_val, max_val = df[col].min(), df[col].max()
            mean_val = df[col].mean()
            context_parts.append(f"{col} ranges from {min_val:.0f} to {max_val:.0f} (average: {mean_val:.1f})")
        
        return "\n".join(context_parts)
