# 📊 Stock Metrics App

A personal web application built with Python and Streamlit that fetches and displays comprehensive financial data for stock tickers using Yahoo Finance API.

## ✨ Features

- **Multi-ticker Analysis**: Input one or more stock tickers (comma-separated)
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
- **Modern UI**: Wide layout with custom styling and professional appearance

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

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

## 📖 How to Use

1. **Enter Stock Tickers**: In the sidebar, enter one or more stock symbols separated by commas
   - Example: `AAPL, MSFT, GOOGL, TSLA`
   - Case insensitive (AAPL = aapl)

2. **Analyze**: Click the "🔍 Analyze Stocks" button

3. **View Results**: 
   - See all metrics in a formatted table
   - Check summary statistics
   - Download data as CSV if needed

4. **Handle Errors**: If any ticker is invalid, you'll see a warning message

## 📊 Sample Data

The app fetches real-time data from Yahoo Finance, including:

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

### File Structure

```
StockMetrics/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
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
