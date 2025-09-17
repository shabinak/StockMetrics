import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime
import warnings
import requests
import os
from typing import Dict, Optional, List
import time

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# Data Source Classes
class DataSource:
    """Base class for data sources"""
    def __init__(self, name: str, api_key: str = None):
        self.name = name
        self.api_key = api_key
    
    def fetch_data(self, ticker: str) -> Optional[Dict]:
        raise NotImplementedError

class YahooFinanceSource(DataSource):
    """Yahoo Finance data source"""
    def __init__(self):
        super().__init__("Yahoo Finance")
    
    def fetch_data(self, ticker: str) -> Optional[Dict]:
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            
            current_price = info.get('currentPrice', info.get('regularMarketPrice', 'N/A'))
            pe_ratio = info.get('trailingPE', 'N/A')
            forward_pe = info.get('forwardPE', 'N/A')
            eps = info.get('trailingEps', 'N/A')
            market_cap = info.get('marketCap', 'N/A')
            dividend_yield = info.get('dividendYield', 'N/A')
            target_price = info.get('targetMeanPrice', 'N/A')
            
            return self._format_data(ticker, current_price, pe_ratio, forward_pe, eps, 
                                   market_cap, dividend_yield, target_price)
        except Exception as e:
            return None
    
    def _format_data(self, ticker, current_price, pe_ratio, forward_pe, eps, 
                    market_cap, dividend_yield, target_price):
        # Format market cap
        if isinstance(market_cap, (int, float)) and market_cap != 'N/A':
            if market_cap >= 1e12:
                market_cap = f"${market_cap/1e12:.2f}T"
            elif market_cap >= 1e9:
                market_cap = f"${market_cap/1e9:.2f}B"
            elif market_cap >= 1e6:
                market_cap = f"${market_cap/1e6:.2f}M"
            else:
                market_cap = f"${market_cap:,.0f}"
        
        # Format dividend yield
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
            'Target Mean Price': target_price,
            'Data Source': self.name
        }

class AlphaVantageSource(DataSource):
    """Alpha Vantage data source"""
    def __init__(self, api_key: str):
        super().__init__("Alpha Vantage", api_key)
        self.base_url = "https://www.alphavantage.co/query"
    
    def fetch_data(self, ticker: str) -> Optional[Dict]:
        if not self.api_key:
            return None
        
        try:
            # Get overview data
            params = {
                'function': 'OVERVIEW',
                'symbol': ticker,
                'apikey': self.api_key
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            data = response.json()
            
            if 'Error Message' in data or 'Note' in data:
                return None
            
            # Extract metrics
            current_price = data.get('PriceToBookRatio', 'N/A')  # Using as proxy for current price
            pe_ratio = data.get('PERatio', 'N/A')
            forward_pe = data.get('ForwardPE', 'N/A')
            eps = data.get('EPS', 'N/A')
            market_cap = data.get('MarketCapitalization', 'N/A')
            dividend_yield = data.get('DividendYield', 'N/A')
            target_price = data.get('AnalystTargetPrice', 'N/A')
            
            return self._format_data(ticker, current_price, pe_ratio, forward_pe, eps, 
                                   market_cap, dividend_yield, target_price)
        except Exception as e:
            return None
    
    def _format_data(self, ticker, current_price, pe_ratio, forward_pe, eps, 
                    market_cap, dividend_yield, target_price):
        # Format market cap
        if isinstance(market_cap, str) and market_cap != 'N/A':
            try:
                market_cap_num = float(market_cap)
                if market_cap_num >= 1e12:
                    market_cap = f"${market_cap_num/1e12:.2f}T"
                elif market_cap_num >= 1e9:
                    market_cap = f"${market_cap_num/1e9:.2f}B"
                elif market_cap_num >= 1e6:
                    market_cap = f"${market_cap_num/1e6:.2f}M"
                else:
                    market_cap = f"${market_cap_num:,.0f}"
            except:
                pass
        
        # Format dividend yield
        if isinstance(dividend_yield, str) and dividend_yield != 'N/A':
            try:
                dividend_yield = f"{float(dividend_yield) * 100:.2f}%"
            except:
                pass
        
        # Format target price
        if isinstance(target_price, str) and target_price != 'N/A':
            try:
                target_price = f"${float(target_price):.2f}"
            except:
                pass
        
        return {
            'Ticker': ticker.upper(),
            'Current Price': f"${current_price:.2f}" if isinstance(current_price, (int, float)) else current_price,
            'P/E Ratio': f"{pe_ratio:.2f}" if isinstance(pe_ratio, (int, float)) else pe_ratio,
            'Forward P/E': f"{forward_pe:.2f}" if isinstance(forward_pe, (int, float)) else forward_pe,
            'EPS': f"${eps:.2f}" if isinstance(eps, (int, float)) else eps,
            'Market Cap': market_cap,
            'Dividend Yield': dividend_yield,
            'Target Mean Price': target_price,
            'Data Source': self.name
        }

class IEXCloudSource(DataSource):
    """IEX Cloud data source"""
    def __init__(self, api_key: str):
        super().__init__("IEX Cloud", api_key)
        self.base_url = "https://cloud.iexapis.com/stable"
    
    def fetch_data(self, ticker: str) -> Optional[Dict]:
        if not self.api_key:
            return None
        
        try:
            # Get company data
            url = f"{self.base_url}/stock/{ticker}/company"
            params = {'token': self.api_key}
            
            response = requests.get(url, params=params, timeout=10)
            if response.status_code != 200:
                return None
            
            company_data = response.json()
            
            # Get quote data
            url = f"{self.base_url}/stock/{ticker}/quote"
            response = requests.get(url, params=params, timeout=10)
            if response.status_code != 200:
                return None
            
            quote_data = response.json()
            
            # Extract metrics
            current_price = quote_data.get('latestPrice', 'N/A')
            pe_ratio = quote_data.get('peRatio', 'N/A')
            market_cap = quote_data.get('marketCap', 'N/A')
            dividend_yield = quote_data.get('dividendYield', 'N/A')
            
            # IEX Cloud doesn't provide all metrics, so we'll use N/A for missing ones
            forward_pe = 'N/A'
            eps = 'N/A'
            target_price = 'N/A'
            
            return self._format_data(ticker, current_price, pe_ratio, forward_pe, eps, 
                                   market_cap, dividend_yield, target_price)
        except Exception as e:
            return None
    
    def _format_data(self, ticker, current_price, pe_ratio, forward_pe, eps, 
                    market_cap, dividend_yield, target_price):
        # Format market cap
        if isinstance(market_cap, (int, float)) and market_cap != 'N/A':
            if market_cap >= 1e12:
                market_cap = f"${market_cap/1e12:.2f}T"
            elif market_cap >= 1e9:
                market_cap = f"${market_cap/1e9:.2f}B"
            elif market_cap >= 1e6:
                market_cap = f"${market_cap/1e6:.2f}M"
            else:
                market_cap = f"${market_cap:,.0f}"
        
        # Format dividend yield
        if isinstance(dividend_yield, (int, float)) and dividend_yield != 'N/A':
            dividend_yield = f"{dividend_yield * 100:.2f}%"
        
        return {
            'Ticker': ticker.upper(),
            'Current Price': f"${current_price:.2f}" if isinstance(current_price, (int, float)) else current_price,
            'P/E Ratio': f"{pe_ratio:.2f}" if isinstance(pe_ratio, (int, float)) else pe_ratio,
            'Forward P/E': f"{forward_pe:.2f}" if isinstance(forward_pe, (int, float)) else forward_pe,
            'EPS': f"${eps:.2f}" if isinstance(eps, (int, float)) else eps,
            'Market Cap': market_cap,
            'Dividend Yield': dividend_yield,
            'Target Mean Price': target_price,
            'Data Source': self.name
        }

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

def get_data_sources(alpha_vantage_key: str = None, iex_cloud_key: str = None) -> List[DataSource]:
    """Get available data sources based on API keys"""
    sources = [YahooFinanceSource()]  # Always available
    
    if alpha_vantage_key:
        sources.append(AlphaVantageSource(alpha_vantage_key))
    
    if iex_cloud_key:
        sources.append(IEXCloudSource(iex_cloud_key))
    
    return sources

def fetch_stock_data_with_fallback(ticker: str, data_sources: List[DataSource]) -> Optional[Dict]:
    """
    Fetch stock data with fallback mechanism across multiple sources
    """
    for i, source in enumerate(data_sources):
        try:
            data = source.fetch_data(ticker)
            if data:
                return data
        except Exception as e:
            if i < len(data_sources) - 1:
                time.sleep(1)  # Brief delay between attempts
            continue
    
    return None

def main():
    # Main header
    st.markdown('<h1 class="main-header">📊 Stock Metrics Website</h1>', unsafe_allow_html=True)
    
    # Sidebar for input
    with st.sidebar:
        st.header("📈 Stock Analysis")
        st.markdown("Enter one or more stock tickers separated by commas.")
        
        # Data Source Selection
        st.markdown("### 🔌 Data Sources")
        data_source_option = st.selectbox(
            "Choose Data Source:",
            ["Yahoo Finance (Free)", "Alpha Vantage (API Key Required)", "IEX Cloud (API Key Required)", "Auto (Try All Available)"],
            help="Select your preferred data source or let the app try all available sources"
        )
        
        # API Key Configuration
        alpha_vantage_key = None
        iex_cloud_key = None
        
        if "Alpha Vantage" in data_source_option or "Auto" in data_source_option:
            alpha_vantage_key = st.text_input(
                "Alpha Vantage API Key:",
                type="password",
                help="Get your free API key from https://www.alphavantage.co/support/#api-key",
                placeholder="Enter your Alpha Vantage API key"
            )
        
        if "IEX Cloud" in data_source_option or "Auto" in data_source_option:
            iex_cloud_key = st.text_input(
                "IEX Cloud API Key:",
                type="password",
                help="Get your free API key from https://iexcloud.io/",
                placeholder="Enter your IEX Cloud API key"
            )
        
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
        
        # Data source info
        st.markdown("---")
        st.markdown("### 🔗 Data Source Info:")
        st.markdown("""
        - **Yahoo Finance**: Free, no API key required
        - **Alpha Vantage**: Free tier available, 5 calls/minute
        - **IEX Cloud**: Free tier available, 50,000 calls/month
        """)
    
    # Main content area
    if analyze_button and ticker_input:
        # Parse tickers
        tickers = [ticker.strip().upper() for ticker in ticker_input.split(',') if ticker.strip()]
        
        if not tickers:
            st.error("Please enter at least one valid ticker symbol.")
            return
        
        # Get data sources based on selection
        if "Yahoo Finance" in data_source_option:
            data_sources = [YahooFinanceSource()]
        elif "Alpha Vantage" in data_source_option:
            if not alpha_vantage_key:
                st.error("Please provide an Alpha Vantage API key.")
                return
            data_sources = [AlphaVantageSource(alpha_vantage_key)]
        elif "IEX Cloud" in data_source_option:
            if not iex_cloud_key:
                st.error("Please provide an IEX Cloud API key.")
                return
            data_sources = [IEXCloudSource(iex_cloud_key)]
        else:  # Auto mode
            data_sources = get_data_sources(alpha_vantage_key, iex_cloud_key)
        
        # Show loading spinner
        with st.spinner(f"Fetching data for {len(tickers)} stock(s) using {len(data_sources)} data source(s)..."):
            # Fetch data for all tickers
            stock_data = []
            failed_tickers = []
            
            for ticker in tickers:
                data = fetch_stock_data_with_fallback(ticker, data_sources)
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
                
                st.dataframe(styled_df, width='stretch')
                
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
                st.warning(f"⚠️ Could not fetch data for: {', '.join(failed_tickers)}")
    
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
