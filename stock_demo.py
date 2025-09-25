"""
Demo script for Stock Analysis Program
======================================
This script demonstrates the basic usage of the StockAnalyzer class
"""

from StockAnalysis import StockAnalyzer
import matplotlib.pyplot as plt

def quick_demo():
    """Quick demo of the stock analysis functionality"""
    
    print("=== Stock Analysis Demo ===")
    
    # Create analyzer for Apple stock
    analyzer = StockAnalyzer("AAPL")
    
    # Get stock information
    analyzer.get_stock_info()
    
    # Fetch 6 months of data
    data = analyzer.fetch_data("6mo")
    
    if data is not None:
        # Display summary statistics
        analyzer.display_summary_statistics()
        
        # Create a simple closing price plot
        print("\nGenerating closing price plot...")
        analyzer.plot_closing_price()
        
        print("Demo completed successfully!")
    else:
        print("Failed to fetch data.")

if __name__ == "__main__":
    quick_demo()