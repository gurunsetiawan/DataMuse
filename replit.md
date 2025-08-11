# Creative AI Analytics

## Overview

Creative AI Analytics is a Streamlit-based web application that provides AI-powered data analysis tools specifically designed for creative professionals and digital marketers. The application allows users to upload creative data (CSV, JSON, Excel formats) and generates comprehensive insights, visualizations, and performance metrics using OpenAI's GPT-4o model. The tool focuses on creative industry KPIs such as engagement rates, reach, impressions, content performance, and audience behavior analysis.

## Recent Changes (August 11, 2025)

✓ **Complete Application Deployed** - Full Creative AI Analytics tool is running and operational
✓ **Sample Data Generated** - Created realistic sample datasets for demonstration (175 posts over 90 days)
✓ **Multi-format Support Implemented** - CSV, JSON, and Excel file upload capabilities
✓ **AI Integration Configured** - OpenAI GPT-4o model integrated for insights generation
✓ **Comprehensive Documentation Added** - Complete README.md with installation, usage, and examples
✓ **All Features Functional** - Dashboard, AI insights, visualizations, natural language queries, and reporting
✓ **Security Implementation Complete** - Added .gitignore, .env.example, config templates, and SECURITY.md for credential protection

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Streamlit for rapid web application development
- **UI Components**: Streamlit's built-in widgets for file upload, sidebar navigation, and content display
- **State Management**: Streamlit session state for maintaining user data and processed results across interactions
- **Caching**: Streamlit's `@st.cache_resource` decorator for optimizing processor initialization

### Backend Architecture
- **Modular Design**: Utility-based architecture with separate modules for distinct functionalities:
  - `DataProcessor`: Handles file loading, data cleaning, and preprocessing
  - `AIInsights`: Manages OpenAI API integration for generating insights
  - `CreativeMetrics`: Calculates industry-specific KPIs and metrics
  - `Visualizations`: Creates interactive charts and graphs using Plotly

### Data Processing Pipeline
- **Multi-format Support**: Handles CSV, JSON, Excel (xlsx/xls) file formats
- **Data Standardization**: Automatic column name standardization and date conversion
- **Missing Value Handling**: Built-in data cleaning and preprocessing capabilities
- **Creative Metrics Extraction**: Automatic detection and calculation of engagement rates, reach, impressions, and other creative industry metrics

### AI Integration
- **Model**: Uses OpenAI's GPT-4o model for generating insights
- **Structured Output**: AI responses formatted as JSON with specific categories (key findings, trends, recommendations, performance insights, opportunities)
- **Domain Expertise**: System prompts positioned for creative industry and digital marketing analytics expertise

### Visualization Engine
- **Library**: Plotly Express and Plotly Graph Objects for interactive visualizations
- **Chart Types**: Time series analysis, distribution charts, multi-line performance tracking, histograms, and box plots
- **Responsive Design**: Charts automatically adapt to available data columns and types

## External Dependencies

### Core Libraries
- **Streamlit**: Web application framework for the user interface
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing operations
- **Plotly**: Interactive data visualization library

### AI Services
- **OpenAI API**: GPT-4o model for generating AI-powered insights and recommendations
- **Authentication**: Requires OPENAI_API_KEY environment variable for API access

### Data Processing
- **JSON**: Built-in Python library for JSON data handling
- **IO**: Standard library for file input/output operations
- **Base64**: For potential file encoding/decoding operations

### Date/Time Handling
- **DateTime**: Python's built-in datetime module for temporal data processing
- **Timedelta**: For date range calculations and time-based analysis

### Development Dependencies
- **OS**: Environment variable management for API keys and configuration