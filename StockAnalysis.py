"""
Stock Price Data Fetcher & Plotter
===================================
This program demonstrates:
- Importing libraries (yfinance, matplotlib.pyplot)
- Basic API calls to fetch stock data
- Simple plotting for data visualization
- Understanding stock market data (Open, High, Low, Close)
- Visualizing volatility and long-term trends

Author: Pranav Koradiya
Date: September 24, 2025
"""

import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta
import numpy as np

class StockAnalyzer:
    """A class to fetch and analyze stock data"""
    
    def __init__(self, ticker_symbol):
        """
        Initialize the StockAnalyzer with a ticker symbol
        
        Args:
            ticker_symbol (str): Stock ticker symbol (e.g., 'AAPL', 'GOOGL', 'MSFT')
        """
        self.ticker_symbol = ticker_symbol.upper()
        self.stock_data = None
        self.ticker = yf.Ticker(self.ticker_symbol)
    
    def fetch_data(self, period="1y"):
        """
        Fetch historical stock data
        
        Args:
            period (str): Time period to fetch data for
                         Options: '1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max'
        """
        try:
            print(f"Fetching data for {self.ticker_symbol}...")
            self.stock_data = self.ticker.history(period=period)
            
            if self.stock_data.empty:
                raise ValueError(f"No data found for ticker symbol: {self.ticker_symbol}")
            
            print(f"Successfully fetched {len(self.stock_data)} days of data")
            return self.stock_data
            
        except Exception as e:
            print(f"Error fetching data: {e}")
            return None
    
    def get_stock_info(self):
        """Get basic information about the stock"""
        try:
            info = self.ticker.info
            company_name = info.get('longName', 'N/A')
            sector = info.get('sector', 'N/A')
            current_price = info.get('currentPrice', 'N/A')
            
            print(f"\n--- Stock Information ---")
            print(f"Company: {company_name}")
            print(f"Ticker: {self.ticker_symbol}")
            print(f"Sector: {sector}")
            print(f"Current Price: ${current_price}")
            print("-" * 25)
            
        except Exception as e:
            print(f"Could not fetch stock info: {e}")
    
    def plot_closing_price(self):
        """Plot the closing price over time"""
        if self.stock_data is None or self.stock_data.empty:
            print("No data to plot. Please fetch data first.")
            return
        
        plt.figure(figsize=(12, 6))
        plt.plot(self.stock_data.index, self.stock_data['Close'], linewidth=2, color='blue')
        plt.title(f'{self.ticker_symbol} - Closing Price Over Time', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Closing Price ($)', fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    def plot_ohlc_analysis(self):
        """Plot Open, High, Low, Close prices"""
        if self.stock_data is None or self.stock_data.empty:
            print("No data to plot. Please fetch data first.")
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Plot 1: OHLC prices
        ax1.plot(self.stock_data.index, self.stock_data['Open'], label='Open', alpha=0.7)
        ax1.plot(self.stock_data.index, self.stock_data['High'], label='High', alpha=0.7)
        ax1.plot(self.stock_data.index, self.stock_data['Low'], label='Low', alpha=0.7)
        ax1.plot(self.stock_data.index, self.stock_data['Close'], label='Close', linewidth=2)
        
        ax1.set_title(f'{self.ticker_symbol} - OHLC Prices', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Price ($)', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Volume
        ax2.bar(self.stock_data.index, self.stock_data['Volume'], alpha=0.6, color='orange')
        ax2.set_title(f'{self.ticker_symbol} - Trading Volume', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Date', fontsize=12)
        ax2.set_ylabel('Volume', fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    def calculate_volatility(self):
        """Calculate and visualize stock volatility"""
        if self.stock_data is None or self.stock_data.empty:
            print("No data available for volatility calculation.")
            return
        
        # Calculate daily returns
        daily_returns = self.stock_data['Close'].pct_change().dropna()
        
        # Calculate rolling volatility (30-day window)
        rolling_volatility = daily_returns.rolling(window=30).std() * np.sqrt(252)  # Annualized
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Plot daily returns
        ax1.plot(daily_returns.index, daily_returns, alpha=0.7, color='red')
        ax1.set_title(f'{self.ticker_symbol} - Daily Returns', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Daily Return (%)', fontsize=12)
        ax1.grid(True, alpha=0.3)
        ax1.axhline(y=0, color='black', linestyle='-', alpha=0.5)
        
        # Plot rolling volatility
        ax2.plot(rolling_volatility.index, rolling_volatility, color='purple', linewidth=2)
        ax2.set_title(f'{self.ticker_symbol} - 30-Day Rolling Volatility (Annualized)', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Date', fontsize=12)
        ax2.set_ylabel('Volatility', fontsize=12)
        ax2.grid(True, alpha=0.3)
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        
        # Print volatility statistics
        avg_volatility = rolling_volatility.mean()
        current_volatility = rolling_volatility.iloc[-1]
        print(f"\n--- Volatility Analysis ---")
        print(f"Average Volatility: {avg_volatility:.2%}")
        print(f"Current Volatility: {current_volatility:.2%}")
        print("-" * 25)
    
    def display_summary_statistics(self):
        """Display summary statistics of the stock data"""
        if self.stock_data is None or self.stock_data.empty:
            print("No data available for summary statistics.")
            return
        
        print(f"\n--- Summary Statistics for {self.ticker_symbol} ---")
        print(self.stock_data[['Open', 'High', 'Low', 'Close', 'Volume']].describe())
        print("-" * 50)


def main():
    """Main function to demonstrate the Stock Analysis program"""
    
    print("=== Stock Price Data Fetcher & Plotter ===")
    print("This program fetches and analyzes stock market data")
    print()
    
    # Get user input for stock ticker
    while True:
        ticker = input("Enter a stock ticker symbol (e.g., AAPL, GOOGL, MSFT): ").strip()
        if ticker:
            break
        print("Please enter a valid ticker symbol.")
    
    # Get time period
    print("\nAvailable time periods:")
    print("1d, 5d, 1mo, 3mo, 6mo, 1y (default), 2y, 5y, 10y, ytd, max")
    period = input("Enter time period (press Enter for 1y): ").strip()
    if not period:
        period = "1y"
    
    # Create analyzer instance
    analyzer = StockAnalyzer(ticker)
    
    # Get stock information
    analyzer.get_stock_info()
    
    # Fetch data
    data = analyzer.fetch_data(period)
    
    if data is not None:
        # Display summary statistics
        analyzer.display_summary_statistics()
        
        # Create plots
        print("\nGenerating plots...")
        
        # Plot closing price
        analyzer.plot_closing_price()
        
        # Plot OHLC analysis
        analyzer.plot_ohlc_analysis()
        
        # Calculate and plot volatility
        analyzer.calculate_volatility()
        
        print(f"\nAnalysis complete for {ticker}!")
    else:
        print("Failed to fetch data. Please check the ticker symbol and try again.")


if __name__ == "__main__":
    # Example usage with popular stocks
    print("Stock Analysis Program")
    print("=" * 50)
    
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please make sure you have the required libraries installed:")
        print("pip install yfinance matplotlib pandas numpy")
