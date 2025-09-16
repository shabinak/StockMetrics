import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# Configure Streamlit page
st.set_page_config(
    page_title="Stock Metrics App",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        color: #1f77b4;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .error-message {
        background-color: #ffebee;
        color: #c62828;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #c62828;
    }
    .success-message {
        background-color: #e8f5e8;
        color: #2e7d32;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2e7d32;
    }
</style>
""", unsafe_allow_html=True)

def fetch_stock_data(ticker):
    """
    Fetch stock data for a given ticker using yfinance
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Extract required metrics with error handling
        current_price = info.get('currentPrice', info.get('regularMarketPrice', 'N/A'))
        pe_ratio = info.get('trailingPE', 'N/A')
        forward_pe = info.get('forwardPE', 'N/A')
        eps = info.get('trailingEps', 'N/A')
        market_cap = info.get('marketCap', 'N/A')
        dividend_yield = info.get('dividendYield', 'N/A')
        target_price = info.get('targetMeanPrice', 'N/A')
        
        # Format market cap for better readability
        if isinstance(market_cap, (int, float)) and market_cap != 'N/A':
            if market_cap >= 1e12:
                market_cap = f"${market_cap/1e12:.2f}T"
            elif market_cap >= 1e9:
                market_cap = f"${market_cap/1e9:.2f}B"
            elif market_cap >= 1e6:
                market_cap = f"${market_cap/1e6:.2f}M"
            else:
                market_cap = f"${market_cap:,.0f}"
        
        # Format dividend yield as percentage
        if isinstance(dividend_yield, (int, float)) and dividend_yield != 'N/A':
            dividend_yield = f"{dividend_yield * 100:.2f}%"
        
        # Format target price
        if isinstance(target_price, (int, float)) and target_price != 'N/A':
            target_price = f"${target_price:.2f}"
        
        return {
            'Ticker': ticker.upper(),
            'Current Price': f"${current_price:.2f}" if isinstance(current_price, (int, float)) else current_price,
            'P/E Ratio': f"{pe_ratio:.2f}" if isinstance(pe_ratio, (int, float)) else pe_ratio,
            'Forward P/E': f"{forward_pe:.2f}" if isinstance(forward_pe, (int, float)) else forward_pe,
            'EPS': f"${eps:.2f}" if isinstance(eps, (int, float)) else eps,
            'Market Cap': market_cap,
            'Dividend Yield': dividend_yield,
            'Target Mean Price': target_price
        }
    except Exception as e:
        st.error(f"Error fetching data for {ticker}: {str(e)}")
        return None

def main():
    # Main header
    st.markdown('<h1 class="main-header">📊 Stock Metrics Website</h1>', unsafe_allow_html=True)
    
    # Sidebar for input
    with st.sidebar:
        st.header("📈 Stock Analysis")
        st.markdown("Enter one or more stock tickers separated by commas.")
        
        # Input for tickers
        ticker_input = st.text_input(
            "Enter Stock Tickers:",
            placeholder="e.g., AAPL, MSFT, GOOGL",
            help="Enter stock symbols separated by commas"
        )
        
        # Submit button
        analyze_button = st.button("🔍 Analyze Stocks", type="primary")
        
        # Additional info
        st.markdown("---")
        st.markdown("### 📋 Available Metrics:")
        st.markdown("""
        - **Current Price**: Latest stock price
        - **P/E Ratio**: Price-to-Earnings ratio
        - **Forward P/E**: Forward Price-to-Earnings ratio
        - **EPS**: Earnings Per Share
        - **Market Cap**: Market Capitalization
        - **Dividend Yield**: Annual dividend yield
        - **Target Mean Price**: Analyst target price
        """)
    
    # Main content area
    if analyze_button and ticker_input:
        # Parse tickers
        tickers = [ticker.strip().upper() for ticker in ticker_input.split(',') if ticker.strip()]
        
        if not tickers:
            st.error("Please enter at least one valid ticker symbol.")
            return
        
        # Show loading spinner
        with st.spinner(f"Fetching data for {len(tickers)} stock(s)..."):
            # Fetch data for all tickers
            stock_data = []
            failed_tickers = []
            
            for ticker in tickers:
                data = fetch_stock_data(ticker)
                if data:
                    stock_data.append(data)
                else:
                    failed_tickers.append(ticker)
            
            # Display results
            if stock_data:
                # Success message
                st.markdown(f'<div class="success-message">✅ Successfully fetched data for {len(stock_data)} stock(s)</div>', 
                           unsafe_allow_html=True)
                
                # Create DataFrame
                df = pd.DataFrame(stock_data)
                
                # Display metrics table
                st.markdown("### 📊 Stock Metrics")
                
                # Style the dataframe
                styled_df = df.style.set_properties(**{
                    'text-align': 'left',
                    'font-size': '14px'
                }).set_table_styles([
                    {'selector': 'thead th', 'props': [('background-color', '#1f77b4'), ('color', 'white'), ('font-weight', 'bold')]},
                    {'selector': 'tbody tr:nth-child(even)', 'props': [('background-color', '#f8f9fa')]},
                    {'selector': 'tbody tr:hover', 'props': [('background-color', '#e3f2fd')]}
                ])
                
                st.dataframe(styled_df, use_container_width=True)
                
                # Download CSV button
                csv = df.to_csv(index=False)
                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name=f"stock_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    help="Download the stock metrics data as a CSV file"
                )
                
                # Display summary statistics
                st.markdown("### 📈 Summary Statistics")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Stocks Analyzed", len(stock_data))
                
                with col2:
                    valid_prices = [float(data['Current Price'].replace('$', '')) for data in stock_data 
                                  if data['Current Price'] != 'N/A']
                    if valid_prices:
                        avg_price = np.mean(valid_prices)
                        st.metric("Average Price", f"${avg_price:.2f}")
                
                with col3:
                    valid_pe = [float(data['P/E Ratio']) for data in stock_data 
                               if data['P/E Ratio'] != 'N/A']
                    if valid_pe:
                        avg_pe = np.mean(valid_pe)
                        st.metric("Average P/E Ratio", f"{avg_pe:.2f}")
            
            # Show failed tickers if any
            if failed_tickers:
                st.markdown(f'<div class="error-message">⚠️ Failed to fetch data for: {", ".join(failed_tickers)}</div>', 
                           unsafe_allow_html=True)
    
    elif analyze_button and not ticker_input:
        st.warning("Please enter at least one stock ticker symbol.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; margin-top: 2rem;'>
        <p>📊 Stock Metrics App | Built with Streamlit & Yahoo Finance</p>
        <p>Data provided by Yahoo Finance API</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
