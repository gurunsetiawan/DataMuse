import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import io
import base64

# Import utility modules
from utils.data_processor import DataProcessor
from utils.ai_insights import AIInsights
from utils.visualizations import create_visualizations
from utils.creative_metrics import CreativeMetrics

# Page configuration
st.set_page_config(
    page_title="Creative AI Analytics",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'data' not in st.session_state:
    st.session_state.data = None
if 'processed_data' not in st.session_state:
    st.session_state.processed_data = None
if 'insights' not in st.session_state:
    st.session_state.insights = None

# Initialize utility classes
@st.cache_resource
def get_processors():
    return {
        'data_processor': DataProcessor(),
        'ai_insights': AIInsights(),
        'creative_metrics': CreativeMetrics()
    }

processors = get_processors()

# Main app
def main():
    st.title("🎨 Creative AI Analytics")
    st.markdown("**AI-powered data analysis tool for creatives - discover insights and trends in your creative data**")
    
    # Sidebar for navigation and data upload
    with st.sidebar:
        st.header("📊 Data Upload")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Upload your creative data",
            type=['csv', 'json', 'xlsx', 'xls'],
            help="Upload CSV, JSON, or Excel files containing your creative metrics"
        )
        
        if uploaded_file is not None:
            try:
                # Process uploaded file
                st.session_state.data = processors['data_processor'].load_data(uploaded_file)
                st.session_state.processed_data = processors['data_processor'].preprocess_data(st.session_state.data)
                st.success(f"✅ Loaded {len(st.session_state.data)} rows")
                
                # Show data preview
                with st.expander("Data Preview"):
                    st.dataframe(st.session_state.data.head())
                    
            except Exception as e:
                st.error(f"❌ Error loading data: {str(e)}")
        
        st.divider()
        
        # Data type selection
        if st.session_state.data is not None:
            st.header("🎯 Data Type")
            data_type = st.selectbox(
                "Select your data type",
                ["Social Media Metrics", "Project Analytics", "Audience Data", "Content Performance", "Campaign Data"],
                help="This helps AI provide more relevant insights"
            )
            
            st.header("📈 Analysis Options")
            analysis_options = st.multiselect(
                "Select analysis types",
                ["Trend Analysis", "Performance Insights", "Audience Analysis", "Content Optimization", "Competitive Analysis"],
                default=["Trend Analysis", "Performance Insights"]
            )
    
    # Main content area
    if st.session_state.data is None:
        # Welcome screen
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            ## 🚀 Get Started
            
            Upload your creative data to begin analyzing:
            
            **📱 Social Media Metrics**
            - Engagement rates, reach, impressions
            - Follower growth, demographics
            - Post performance data
            
            **🎬 Content Performance**
            - View counts, completion rates
            - Click-through rates, conversions
            - Content categorization
            
            **👥 Audience Analytics**
            - Demographics, interests
            - Behavior patterns, preferences
            - Engagement timing
            
            **📊 Project Analytics**
            - Budget vs performance
            - Timeline analysis, ROI
            - Resource allocation
            """)
            
            st.info("💡 **Pro Tip:** Include date columns for better trend analysis and time-based insights!")
    else:
        # Create tabs for different sections
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Dashboard", "🤖 AI Insights", "📈 Visualizations", "💬 Query Data", "📄 Reports"])
        
        with tab1:
            display_dashboard()
        
        with tab2:
            display_ai_insights(data_type, analysis_options)
        
        with tab3:
            display_visualizations()
        
        with tab4:
            display_query_interface()
        
        with tab5:
            display_reports()

def display_dashboard():
    """Display the main metrics dashboard"""
    st.header("📊 Creative Metrics Dashboard")
    
    if st.session_state.processed_data is not None:
        # Calculate key metrics
        metrics = processors['creative_metrics'].calculate_metrics(st.session_state.processed_data)
        
        # Display key metrics in columns
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Records", len(st.session_state.data))
        
        with col2:
            if 'engagement_rate' in metrics:
                st.metric("Avg Engagement", f"{metrics['engagement_rate']:.1f}%")
            else:
                st.metric("Data Points", len(st.session_state.data.columns))
        
        with col3:
            if 'reach' in metrics:
                st.metric("Total Reach", f"{metrics['reach']:,}")
            else:
                # Show date range if available
                date_cols = st.session_state.data.select_dtypes(include=['datetime64']).columns
                if len(date_cols) > 0:
                    date_range = st.session_state.data[date_cols[0]].max() - st.session_state.data[date_cols[0]].min()
                    st.metric("Date Range", f"{date_range.days} days")
                else:
                    st.metric("Numeric Columns", len(st.session_state.data.select_dtypes(include=[np.number]).columns))
        
        with col4:
            if 'conversion_rate' in metrics:
                st.metric("Conversion Rate", f"{metrics['conversion_rate']:.2f}%")
            else:
                st.metric("Missing Values", st.session_state.data.isnull().sum().sum())
        
        st.divider()
        
        # Show data summary
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📋 Data Summary")
            summary_df = st.session_state.data.describe()
            st.dataframe(summary_df)
        
        with col2:
            st.subheader("🔍 Data Types")
            types_df = pd.DataFrame({
                'Column': st.session_state.data.columns,
                'Type': st.session_state.data.dtypes,
                'Non-Null Count': st.session_state.data.count()
            })
            st.dataframe(types_df)

def display_ai_insights(data_type, analysis_options):
    """Display AI-powered insights"""
    st.header("🤖 AI-Powered Insights")
    
    if st.button("🔄 Generate Fresh Insights", type="primary"):
        with st.spinner("🧠 AI is analyzing your data..."):
            try:
                insights = processors['ai_insights'].generate_insights(
                    st.session_state.processed_data, 
                    data_type, 
                    analysis_options
                )
                st.session_state.insights = insights
            except Exception as e:
                st.error(f"❌ Error generating insights: {str(e)}")
    
    if st.session_state.insights:
        insights = st.session_state.insights
        
        # Display insights in expandable sections
        if 'key_findings' in insights:
            with st.expander("🔑 Key Findings", expanded=True):
                for i, finding in enumerate(insights['key_findings'], 1):
                    st.markdown(f"**{i}.** {finding}")
        
        if 'trends' in insights:
            with st.expander("📈 Trend Analysis"):
                for trend in insights['trends']:
                    st.markdown(f"• {trend}")
        
        if 'recommendations' in insights:
            with st.expander("💡 AI Recommendations"):
                for i, rec in enumerate(insights['recommendations'], 1):
                    st.markdown(f"**{i}.** {rec}")
        
        if 'performance_insights' in insights:
            with st.expander("🎯 Performance Insights"):
                for insight in insights['performance_insights']:
                    st.markdown(f"• {insight}")
        
        if 'opportunities' in insights:
            st.success("🚀 **Growth Opportunities Identified**")
            for opp in insights['opportunities']:
                st.markdown(f"• {opp}")

def display_visualizations():
    """Display interactive visualizations"""
    st.header("📈 Data Visualizations")
    
    if st.session_state.processed_data is not None:
        # Create visualizations
        charts = create_visualizations(st.session_state.processed_data)
        
        # Display charts
        for chart_name, chart in charts.items():
            st.subheader(chart_name.replace('_', ' ').title())
            st.plotly_chart(chart, use_container_width=True)
    else:
        st.info("📊 Upload data to see visualizations")

def display_query_interface():
    """Natural language querying interface"""
    st.header("💬 Query Your Data")
    st.markdown("Ask questions about your data in natural language!")
    
    # Query input
    query = st.text_input(
        "What would you like to know about your data?",
        placeholder="e.g., What's the trend in engagement over time? Which content performs best?"
    )
    
    if st.button("🔍 Analyze Query") and query:
        with st.spinner("🤖 Processing your question..."):
            try:
                response = processors['ai_insights'].process_natural_query(
                    st.session_state.processed_data, 
                    query
                )
                
                st.markdown("### 🎯 Analysis Results")
                st.markdown(response['answer'])
                
                if 'data_insights' in response:
                    st.markdown("### 📊 Data Insights")
                    for insight in response['data_insights']:
                        st.markdown(f"• {insight}")
                
                if 'visualization_suggestion' in response:
                    st.info(f"💡 **Visualization Suggestion:** {response['visualization_suggestion']}")
                        
            except Exception as e:
                st.error(f"❌ Error processing query: {str(e)}")
    
    # Sample queries
    st.markdown("### 💭 Sample Questions")
    sample_queries = [
        "What are the top performing content types?",
        "How has engagement changed over the last month?",
        "Which audience segments are most active?",
        "What time of day gets the best engagement?",
        "How do weekends compare to weekdays for performance?"
    ]
    
    for i, sample in enumerate(sample_queries):
        if st.button(f"📝 {sample}", key=f"sample_{i}"):
            st.experimental_set_query_params(query=sample)

def display_reports():
    """Generate and display automated reports"""
    st.header("📄 Automated Reports")
    
    report_type = st.selectbox(
        "Select Report Type",
        ["Executive Summary", "Performance Analysis", "Trend Report", "Audience Insights", "Content Strategy"]
    )
    
    col1, col2 = st.columns(2)
    with col1:
        date_range = st.selectbox(
            "Time Period",
            ["Last 7 Days", "Last 30 Days", "Last 90 Days", "All Time"]
        )
    
    with col2:
        format_type = st.selectbox(
            "Export Format",
            ["View in App", "Download PDF", "Download CSV"]
        )
    
    if st.button("📊 Generate Report", type="primary"):
        with st.spinner("📝 Generating your report..."):
            try:
                report = processors['ai_insights'].generate_report(
                    st.session_state.processed_data,
                    report_type,
                    date_range
                )
                
                st.markdown("### 📋 Report Generated")
                st.markdown(report['summary'])
                
                if 'sections' in report:
                    for section_name, content in report['sections'].items():
                        with st.expander(section_name.replace('_', ' ').title()):
                            st.markdown(content)
                
                # Export options
                if format_type == "Download CSV" and 'data_export' in report:
                    csv = report['data_export'].to_csv(index=False)
                    st.download_button(
                        "⬇️ Download CSV Report",
                        csv,
                        f"creative_analytics_report_{datetime.now().strftime('%Y%m%d')}.csv",
                        "text/csv"
                    )
                        
            except Exception as e:
                st.error(f"❌ Error generating report: {str(e)}")

if __name__ == "__main__":
    main()
