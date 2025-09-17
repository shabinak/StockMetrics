# 📊 Stock Metrics App

A personal web application built with Python and Streamlit that fetches and displays comprehensive financial data for stock tickers using Yahoo Finance API.

## ✨ Features

- **Multi-ticker Analysis**: Input one or more stock tickers (comma-separated)
- **Multiple Data Sources**: 
  - Yahoo Finance (Free, no API key required)
  - Alpha Vantage (Free tier: 5 calls/minute)
  - IEX Cloud (Free tier: 50,000 calls/month)
  - Auto mode with fallback between sources
- **Comprehensive Metrics**: 
  - Current Price
  - P/E Ratio (trailing)
  - Forward P/E Ratio
  - Earnings Per Share (EPS)
  - Market Capitalization
  - Dividend Yield
  - Target Mean Price
- **Interactive Table**: Clean, responsive data display with hover effects
- **CSV Export**: Download analysis results as CSV file
- **Error Handling**: Graceful handling of invalid tickers or missing data
- **Fallback Mechanism**: Automatically tries multiple data sources if one fails
- **Modern UI**: Wide layout with custom styling and professional appearance

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Local Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd StockMetrics
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

### 🌐 Deploy Online

**Easiest Option - Streamlit Cloud:**
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy in 2 clicks!

**Other Options:**
- Railway, Heroku, Docker, VPS
- See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions

## 📖 How to Use

1. **Choose Data Source**: Select your preferred data source from the dropdown:
   - **Yahoo Finance (Free)**: No API key required, always available
   - **Alpha Vantage**: Requires free API key, 5 calls/minute limit
   - **IEX Cloud**: Requires free API key, 50,000 calls/month limit
   - **Auto**: Tries all available sources with fallback

2. **Enter API Keys** (if using Alpha Vantage or IEX Cloud):
   - Get free API keys from the respective websites
   - Enter them in the password fields in the sidebar

3. **Enter Stock Tickers**: In the sidebar, enter one or more stock symbols separated by commas
   - Example: `AAPL, MSFT, GOOGL, TSLA`
   - Case insensitive (AAPL = aapl)

4. **Analyze**: Click the "🔍 Analyze Stocks" button

5. **View Results**: 
   - See all metrics in a formatted table with data source information
   - Check summary statistics
   - Download data as CSV if needed

6. **Handle Errors**: If any ticker is invalid, the app will try other data sources automatically

## 🔑 Getting API Keys

### Alpha Vantage (Free)
1. Visit [https://www.alphavantage.co/support/#api-key](https://www.alphavantage.co/support/#api-key)
2. Fill out the form with your email
3. Get your free API key (5 calls/minute limit)

### IEX Cloud (Free)
1. Visit [https://iexcloud.io/](https://iexcloud.io/)
2. Sign up for a free account
3. Get your API token (50,000 calls/month limit)

### Yahoo Finance
- No API key required
- Always available as fallback option

## 📊 Sample Data

The app fetches real-time data from multiple sources, including:

| Metric | Description |
|--------|-------------|
| Current Price | Latest stock price |
| P/E Ratio | Price-to-Earnings ratio (trailing) |
| Forward P/E | Forward Price-to-Earnings ratio |
| EPS | Earnings Per Share |
| Market Cap | Market Capitalization (formatted) |
| Dividend Yield | Annual dividend yield percentage |
| Target Mean Price | Analyst consensus target price |

## 🛠️ Technical Details

### Dependencies

- **streamlit**: Web application framework
- **yfinance**: Yahoo Finance data fetching
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **requests**: HTTP requests for API calls
- **python-dotenv**: Environment variable management

### File Structure

```
StockMetrics/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── config_example.py      # API key configuration template
└── README.md             # This file
```

## 🔧 Customization

### Adding New Metrics

To add additional financial metrics, modify the `fetch_stock_data()` function in `app.py`:

```python
# Add new metric
new_metric = info.get('newMetricKey', 'N/A')

# Add to return dictionary
return {
    # ... existing metrics
    'New Metric': new_metric
}
```

### Styling Changes

Customize the app appearance by modifying the CSS in the `st.markdown()` section at the top of `app.py`.

## ⚠️ Important Notes

- **Data Source**: This app uses Yahoo Finance API, which is free but has rate limits
- **Accuracy**: Data accuracy depends on Yahoo Finance's data quality
- **Internet Required**: The app needs an active internet connection to fetch data
- **Ticker Format**: Use standard ticker symbols (e.g., AAPL, not Apple Inc.)

## 🐛 Troubleshooting

### Common Issues

1. **"Module not found" error**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`

2. **No data returned for valid tickers**
   - Check your internet connection
   - Verify ticker symbols are correct
   - Yahoo Finance may be temporarily unavailable

3. **App won't start**
   - Ensure you're in the correct directory
   - Check Python version: `python --version`
   - Try: `python -m streamlit run app.py`

### Getting Help

If you encounter issues:
1. Check the error messages in the terminal
2. Verify all dependencies are correctly installed
3. Ensure ticker symbols are valid and properly formatted

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

---

**Happy Stock Analyzing! 📈**
