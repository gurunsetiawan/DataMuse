# Creative AI Analytics 🎨

An AI-powered data analysis tool specifically designed for creative professionals and digital marketers. Upload your creative data and get instant insights, trend analysis, and actionable recommendations powered by OpenAI's latest models.

## Features

### 📊 **Comprehensive Data Analysis**
- **Multi-format Support**: Upload CSV, JSON, Excel (xlsx/xls) files
- **Automatic Data Processing**: Smart column detection and standardization
- **Creative Metrics Calculation**: Engagement rates, CTR, conversion rates, and more
- **Missing Data Handling**: Intelligent preprocessing and cleaning

### 🤖 **AI-Powered Insights**
- **Trend Detection**: Identify patterns and trends in your creative performance
- **Natural Language Queries**: Ask questions about your data in plain English
- **Automated Recommendations**: Get actionable suggestions for improvement
- **Performance Analysis**: Deep dive into what's working and what's not

### 📈 **Interactive Visualizations**
- **Time Series Analysis**: Track performance over time
- **Distribution Charts**: Understand metric distributions and outliers
- **Correlation Analysis**: Discover relationships between different metrics
- **Category Breakdowns**: Compare performance across content types
- **Time-based Patterns**: Analyze performance by hour, day, and season

### 📋 **Automated Reporting**
- **Executive Summaries**: High-level overview for stakeholders
- **Performance Reports**: Detailed analysis with key metrics
- **Trend Reports**: Focus on temporal patterns and changes
- **Export Options**: Download reports as CSV or view in-app

## Getting Started

### Prerequisites
- Python 3.11+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation
1. Clone this repository
2. Install dependencies:
   ```bash
   pip install streamlit pandas numpy plotly openai openpyxl
   ```
3. Set up your environment variables:
   ```bash
   # Copy the environment template
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

### Secure Configuration
This project includes credential protection:
- **`.env.example`** - Template for environment variables
- **`config.example.py`** - Configuration class template  
- **`.streamlit/secrets.toml.example`** - Streamlit secrets template
- **`.gitignore`** - Protects credentials from being committed

**Important**: Never commit actual API keys or credentials to version control.

### Running the Application
```bash
streamlit run app.py --server.port 5000
```

The application will be available at `http://localhost:5000`

## Usage

### 1. **Upload Your Data**
- Use the sidebar to upload your creative data files
- Supported formats: CSV, JSON, Excel
- The tool automatically detects and standardizes common creative metrics

### 2. **Configure Analysis**
- Select your data type (Social Media, Content Performance, etc.)
- Choose analysis options (Trend Analysis, Performance Insights, etc.)

### 3. **Explore Your Data**
- **Dashboard Tab**: View key metrics and data summary
- **AI Insights Tab**: Generate AI-powered analysis and recommendations
- **Visualizations Tab**: Explore interactive charts and graphs
- **Query Data Tab**: Ask questions in natural language
- **Reports Tab**: Generate comprehensive reports

## Data Format Guidelines

### Recommended Column Names
The tool automatically recognizes these common column names:

**Engagement Metrics:**
- `likes`, `shares`, `comments`, `reactions`
- `engagement`, `engagement_rate`

**Reach & Impressions:**
- `reach`, `impressions`, `views`

**Conversion Metrics:**
- `clicks`, `click_through_rate`, `ctr`
- `conversions`, `conversion_rate`

**Content Information:**
- `content_type`, `category`, `title`, `description`

**Time Data:**
- `date`, `timestamp`, `created_at`, `published_at`

### Sample Data Structure
```csv
date,content_type,category,reach,impressions,likes,shares,comments,clicks,conversions
2024-01-01,Photo,Product,5000,7500,150,25,18,45,3
2024-01-02,Video,Educational,8000,12000,320,85,42,96,8
```

## Key Features Explained

### AI Insights Generation
The tool uses OpenAI's GPT-4o model to analyze your data and provide:
- **Key Findings**: Most important discoveries in your data
- **Trend Analysis**: Patterns and changes over time
- **Performance Insights**: What's driving your best (and worst) results
- **Growth Opportunities**: Specific recommendations for improvement
- **Actionable Recommendations**: Concrete next steps

### Natural Language Querying
Ask questions like:
- "What's the trend in engagement over the last month?"
- "Which content type performs best on weekends?"
- "How do video posts compare to photo posts?"
- "What time of day gets the best engagement?"

### Automated Metrics Calculation
The tool automatically calculates:
- **Engagement Rate**: (Likes + Shares + Comments) / Reach × 100
- **Click-Through Rate**: Clicks / Impressions × 100
- **Conversion Rate**: Conversions / Clicks × 100
- **Time-based Features**: Hour, day of week, weekend/weekday patterns

## Architecture

### Project Structure
```
├── app.py                 # Main Streamlit application
├── utils/
│   ├── data_processor.py  # Data loading and preprocessing
│   ├── ai_insights.py     # OpenAI integration for insights
│   ├── creative_metrics.py # Creative industry KPI calculations
│   └── visualizations.py  # Interactive chart generation
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── sample_data.py        # Sample data generation
└── README.md
```

### Technology Stack
- **Frontend**: Streamlit for web interface
- **Data Processing**: Pandas, NumPy
- **Visualizations**: Plotly (interactive charts)
- **AI Integration**: OpenAI GPT-4o
- **File Support**: JSON, CSV, Excel via pandas/openpyxl

## Sample Data

The project includes sample data generators to help you get started:

```bash
python sample_data.py
```

This creates:
- `sample_creative_data.csv` - 90 days of realistic social media metrics
- `sample_audience_data.csv` - Audience demographics and engagement
- `sample_creative_portfolio.xlsx` - Multi-sheet Excel file with summaries

## Configuration

### Environment Variables
- `OPENAI_API_KEY` - Required for AI insights generation

### Streamlit Configuration
The app is configured to run on `0.0.0.0:5000` for deployment compatibility. Configuration is in `.streamlit/config.toml`.

## Use Cases

### Social Media Managers
- Track engagement trends across platforms
- Identify best-performing content types
- Optimize posting schedules
- Generate performance reports for clients

### Content Creators
- Understand audience preferences
- Optimize content strategy
- Track growth metrics
- Identify viral content patterns

### Digital Marketers
- Analyze campaign performance
- Calculate ROI on creative content
- A/B test different content approaches
- Generate client reports

### Creative Agencies
- Benchmark performance across clients
- Identify industry trends
- Optimize creative strategies
- Demonstrate value to clients

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions, issues, or feature requests, please open an issue in the GitHub repository.

---

**Built for creatives, powered by AI** 🚀

Transform your creative data into actionable insights with the latest AI technology.