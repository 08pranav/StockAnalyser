"""
Flask Web App for Stock Analysis
================================
Web frontend for the Stock Price Data Fetcher & Plotter
"""

from flask import Flask, render_template, request, jsonify, send_file
from StockAnalysis import StockAnalyzer
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import io
import base64
import json
from datetime import datetime
import os

app = Flask(__name__)

# Popular stocks list
POPULAR_STOCKS = {
    "Technology": {
        "AAPL": "Apple Inc.",
        "GOOGL": "Alphabet Inc.",
        "MSFT": "Microsoft Corporation",
        "AMZN": "Amazon.com Inc.",
        "META": "Meta Platforms Inc.",
        "NVDA": "NVIDIA Corporation",
        "TSLA": "Tesla Inc.",
        "NFLX": "Netflix Inc.",
        "ADBE": "Adobe Inc.",
        "CRM": "Salesforce Inc."
    },
    "Finance": {
        "JPM": "JPMorgan Chase & Co.",
        "BAC": "Bank of America Corp.",
        "WFC": "Wells Fargo & Company",
        "GS": "Goldman Sachs Group Inc.",
        "MS": "Morgan Stanley",
        "C": "Citigroup Inc.",
        "AXP": "American Express Company",
        "V": "Visa Inc.",
        "MA": "Mastercard Inc.",
        "PYPL": "PayPal Holdings Inc."
    },
    "Healthcare": {
        "JNJ": "Johnson & Johnson",
        "UNH": "UnitedHealth Group Inc.",
        "PFE": "Pfizer Inc.",
        "ABBV": "AbbVie Inc.",
        "TMO": "Thermo Fisher Scientific Inc.",
        "ABT": "Abbott Laboratories",
        "BMY": "Bristol Myers Squibb Co.",
        "CVS": "CVS Health Corporation",
        "MRK": "Merck & Co. Inc.",
        "GILD": "Gilead Sciences Inc."
    },
    "Consumer": {
        "KO": "The Coca-Cola Company",
        "PEP": "PepsiCo Inc.",
        "WMT": "Walmart Inc.",
        "PG": "Procter & Gamble Co.",
        "HD": "The Home Depot Inc.",
        "MCD": "McDonald's Corporation",
        "NKE": "Nike Inc.",
        "SBUX": "Starbucks Corporation",
        "TGT": "Target Corporation",
        "COST": "Costco Wholesale Corporation"
    },
    "Energy": {
        "XOM": "Exxon Mobil Corporation",
        "CVX": "Chevron Corporation",
        "COP": "ConocoPhillips",
        "SLB": "Schlumberger Limited",
        "EOG": "EOG Resources Inc.",
        "MPC": "Marathon Petroleum Corp.",
        "PSX": "Phillips 66",
        "VLO": "Valero Energy Corporation",
        "OXY": "Occidental Petroleum Corp.",
        "HAL": "Halliburton Company"
    },
    "Indian Stocks": {
        "TCS.NS": "Tata Consultancy Services",
        "INFY.NS": "Infosys Limited",
        "HDFCBANK.NS": "HDFC Bank Limited",
        "ICICIBANK.NS": "ICICI Bank Limited",
        "SBI.NS": "State Bank of India",
        "ITC.NS": "ITC Limited",
        "VBL.NS": "Varun Beverages Limited",
        "BHARTIARTL.NS": "Bharti Airtel Limited",
        "HINDUNILVR.NS": "Hindustan Unilever Limited",
        "RELIANCE.NS": "Reliance Industries Limited"
    }
}

def create_plot_base64(fig):
    """Convert matplotlib figure to base64 string"""
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight', dpi=100)
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()
    plt.close(fig)
    return plot_url

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', popular_stocks=POPULAR_STOCKS)

@app.route('/api/stock-info/<ticker>')
def get_stock_info(ticker):
    """Get basic stock information with auto-correction for common tickers"""
    try:
        # Try the original ticker first
        analyzer = StockAnalyzer(ticker)
        info = analyzer.ticker.info
        
        # Check if we got valid data
        if info.get('longName') and info.get('longName') != 'N/A':
            return jsonify({
                'success': True,
                'data': {
                    'longName': info.get('longName', 'N/A'),
                    'sector': info.get('sector', 'N/A'),
                    'industry': info.get('industry', 'N/A'),
                    'currentPrice': info.get('currentPrice', 'N/A'),
                    'marketCap': info.get('marketCap', 'N/A'),
                    'peRatio': info.get('trailingPE', 'N/A'),
                    'dividendYield': info.get('dividendYield', 'N/A'),
                    'fiftyTwoWeekHigh': info.get('fiftyTwoWeekHigh', 'N/A'),
                    'fiftyTwoWeekLow': info.get('fiftyTwoWeekLow', 'N/A')
                }
            })
        
        # If original ticker didn't work, try common variations
        variations = []
        if '.' not in ticker:  # If no exchange specified
            # Try Indian exchanges for common Indian stocks
            indian_stocks = ['VBL', 'TCS', 'INFY', 'HDFC', 'ICICI', 'SBI', 'ITC', 'BHARTI', 'HIND']
            if ticker.upper() in indian_stocks:
                variations = [f'{ticker}.NS', f'{ticker}.BO']
            else:
                # Try common international variations
                variations = [f'{ticker}.L', f'{ticker}.TO', f'{ticker}.AX']
        
        for variant in variations:
            try:
                test_analyzer = StockAnalyzer(variant)
                test_info = test_analyzer.ticker.info
                if test_info.get('longName') and test_info.get('longName') != 'N/A':
                    return jsonify({
                        'success': True,
                        'correctedTicker': variant,
                        'data': {
                            'longName': test_info.get('longName', 'N/A'),
                            'sector': test_info.get('sector', 'N/A'),
                            'industry': test_info.get('industry', 'N/A'),
                            'currentPrice': test_info.get('currentPrice', 'N/A'),
                            'marketCap': test_info.get('marketCap', 'N/A'),
                            'peRatio': test_info.get('trailingPE', 'N/A'),
                            'dividendYield': test_info.get('dividendYield', 'N/A'),
                            'fiftyTwoWeekHigh': test_info.get('fiftyTwoWeekHigh', 'N/A'),
                            'fiftyTwoWeekLow': test_info.get('fiftyTwoWeekLow', 'N/A')
                        }
                    })
            except:
                continue
        
        # If no variations worked, return helpful error
        if variations:
            return jsonify({
                'success': False, 
                'error': f'No data found for {ticker}. Tried variations: {", ".join(variations)}. Try adding exchange suffix like .NS for Indian stocks.'
            })
        else:
            return jsonify({
                'success': False, 
                'error': f'No data found for {ticker}. Make sure the ticker symbol is correct.'
            })
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/analyze', methods=['POST'])
def analyze_stock():
    """Analyze stock and return charts with auto-correction"""
    try:
        data = request.json
        ticker = data.get('ticker', '').upper()
        period = data.get('period', '1y')
        chart_type = data.get('chartType', 'closing')
        
        if not ticker:
            return jsonify({'success': False, 'error': 'Ticker symbol is required'})
        
        # Try original ticker first
        analyzer = StockAnalyzer(ticker)
        stock_data = analyzer.fetch_data(period)
        actual_ticker = ticker
        
        # If original didn't work, try variations
        if stock_data is None or stock_data.empty:
            variations = []
            if '.' not in ticker:  # If no exchange specified
                # Try Indian exchanges for common Indian stocks
                indian_stocks = ['VBL', 'TCS', 'INFY', 'HDFC', 'ICICI', 'SBI', 'ITC', 'BHARTI', 'HIND']
                if ticker.upper() in indian_stocks:
                    variations = [f'{ticker}.NS', f'{ticker}.BO']
                else:
                    # Try common international variations
                    variations = [f'{ticker}.L', f'{ticker}.TO', f'{ticker}.AX']
            
            for variant in variations:
                try:
                    test_analyzer = StockAnalyzer(variant)
                    test_data = test_analyzer.fetch_data(period)
                    if test_data is not None and not test_data.empty:
                        analyzer = test_analyzer
                        stock_data = test_data
                        actual_ticker = variant
                        break
                except:
                    continue
        
        if stock_data is None or stock_data.empty:
            error_msg = f'No data found for {ticker}'
            if variations:
                error_msg += f'. Tried variations: {", ".join(variations)}'
            if ticker == 'VBL':
                error_msg += '. Try "VBL.NS" for Indian stock exchange (NSE) or "VBL.BO" for BSE.'
            return jsonify({'success': False, 'error': error_msg})
        
        # Generate the requested chart
        if chart_type == 'closing':
            fig = create_closing_price_chart(analyzer)
        elif chart_type == 'ohlc':
            fig = create_ohlc_chart(analyzer)
        elif chart_type == 'volatility':
            fig = create_volatility_chart(analyzer)
        else:
            return jsonify({'success': False, 'error': 'Invalid chart type'})
        
        plot_url = create_plot_base64(fig)
        
        # Get summary statistics
        summary_stats = stock_data[['Open', 'High', 'Low', 'Close', 'Volume']].describe()
        stats_dict = {}
        for col in summary_stats.columns:
            stats_dict[col] = {
                'mean': round(summary_stats.loc['mean', col], 2),
                'std': round(summary_stats.loc['std', col], 2),
                'min': round(summary_stats.loc['min', col], 2),
                'max': round(summary_stats.loc['max', col], 2)
            }
        
        response_data = {
            'success': True,
            'chart': plot_url,
            'stats': stats_dict,
            'dataPoints': len(stock_data)
        }
        
        # Add correction notice if ticker was changed
        if actual_ticker != ticker:
            response_data['correctedTicker'] = actual_ticker
            response_data['message'] = f'Using {actual_ticker} instead of {ticker}'
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def create_closing_price_chart(analyzer):
    """Create closing price chart"""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(analyzer.stock_data.index, analyzer.stock_data['Close'], 
            linewidth=2, color='#2E86AB')
    ax.set_title(f'{analyzer.ticker_symbol} - Closing Price Over Time', 
                 fontsize=16, fontweight='bold', color='#2C3E50')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Closing Price ($)', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.tick_params(axis='x', rotation=45)
    
    # Add styling
    fig.patch.set_facecolor('white')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    return fig

def create_ohlc_chart(analyzer):
    """Create OHLC chart with volume"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    
    # OHLC prices
    ax1.plot(analyzer.stock_data.index, analyzer.stock_data['Open'], 
             label='Open', alpha=0.7, color='#3498DB')
    ax1.plot(analyzer.stock_data.index, analyzer.stock_data['High'], 
             label='High', alpha=0.7, color='#2ECC71')
    ax1.plot(analyzer.stock_data.index, analyzer.stock_data['Low'], 
             label='Low', alpha=0.7, color='#E74C3C')
    ax1.plot(analyzer.stock_data.index, analyzer.stock_data['Close'], 
             label='Close', linewidth=2, color='#9B59B6')
    
    ax1.set_title(f'{analyzer.ticker_symbol} - OHLC Prices', 
                  fontsize=14, fontweight='bold', color='#2C3E50')
    ax1.set_ylabel('Price ($)', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Volume
    ax2.bar(analyzer.stock_data.index, analyzer.stock_data['Volume'], 
            alpha=0.6, color='#F39C12')
    ax2.set_title(f'{analyzer.ticker_symbol} - Trading Volume', 
                  fontsize=14, fontweight='bold', color='#2C3E50')
    ax2.set_xlabel('Date', fontsize=12)
    ax2.set_ylabel('Volume', fontsize=12)
    ax2.grid(True, alpha=0.3)
    
    # Styling
    for ax in [ax1, ax2]:
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.tick_params(axis='x', rotation=45)
    
    fig.patch.set_facecolor('white')
    plt.tight_layout()
    return fig

def create_volatility_chart(analyzer):
    """Create volatility analysis chart"""
    import numpy as np
    
    # Calculate daily returns and volatility
    daily_returns = analyzer.stock_data['Close'].pct_change().dropna()
    rolling_volatility = daily_returns.rolling(window=30).std() * np.sqrt(252)
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    
    # Daily returns
    ax1.plot(daily_returns.index, daily_returns, alpha=0.7, color='#E74C3C')
    ax1.set_title(f'{analyzer.ticker_symbol} - Daily Returns', 
                  fontsize=14, fontweight='bold', color='#2C3E50')
    ax1.set_ylabel('Daily Return (%)', fontsize=12)
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=0, color='black', linestyle='-', alpha=0.5)
    
    # Rolling volatility
    ax2.plot(rolling_volatility.index, rolling_volatility, 
             color='#9B59B6', linewidth=2)
    ax2.set_title(f'{analyzer.ticker_symbol} - 30-Day Rolling Volatility (Annualized)', 
                  fontsize=14, fontweight='bold', color='#2C3E50')
    ax2.set_xlabel('Date', fontsize=12)
    ax2.set_ylabel('Volatility', fontsize=12)
    ax2.grid(True, alpha=0.3)
    
    # Styling
    for ax in [ax1, ax2]:
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.tick_params(axis='x', rotation=45)
    
    fig.patch.set_facecolor('white')
    plt.tight_layout()
    return fig

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')
    
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Check if we're in production
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    app.run(host='0.0.0.0', port=port, debug=debug_mode)