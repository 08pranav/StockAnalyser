# 📈 StockAnalyser

A comprehensive web-based stock market analysis application built with Python, Flask, and modern web technologies. Analyze stock market data with beautiful visualizations, interactive charts, and detailed financial insights.

![StockAnalyser Banner](https://img.shields.io/badge/StockAnalyser-📈%20Stock%20Market%20Analysis-blue?style=for-the-badge)

## 🌟 Features

### 📊 **Multiple Analysis Types**
- **Closing Price Charts**: Track stock price trends over time
- **OHLC Analysis**: Open, High, Low, Close prices with volume data
- **Volatility Analysis**: Risk assessment with daily returns and rolling volatility

### 🎯 **User-Friendly Interface**
- **Manual Input**: Enter any stock ticker symbol (AAPL, GOOGL, TSLA, etc.)
- **Popular Stocks Selection**: Choose from 60+ pre-selected stocks across 6 categories:
  - 💻 **Technology** (AAPL, GOOGL, MSFT, NVDA, TSLA, etc.)
  - 💰 **Finance** (JPM, BAC, V, MA, etc.)
  - 🏥 **Healthcare** (JNJ, UNH, PFE, etc.)
  - 🛒 **Consumer** (KO, WMT, MCD, etc.)
  - ⚡ **Energy** (XOM, CVX, etc.)
  - 🇮🇳 **Indian Stocks** (TCS.NS, INFY.NS, VBL.NS, etc.)

### ⏰ **Flexible Time Periods**
- 1 Month, 3 Months, 6 Months
- 1 Year, 2 Years, 5 Years
- Maximum available historical data

### 📈 **Rich Data Display**
- Company information (name, sector, market cap, P/E ratio)
- 52-week high/low prices
- Statistical summaries (mean, min, max, standard deviation)
- Professional, interactive charts
- Auto-correction for ticker symbols

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/08pranav/StockAnalyser.git
   cd StockAnalyser
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to: `http://127.0.0.1:5000`

## 📖 Usage Guide

### 🔍 **Analyzing Stocks**

#### Method 1: Manual Input
1. Type a stock ticker in the input field (e.g., `AAPL`, `GOOGL`, `VBL.NS`)
2. Select your preferred time period and chart type
3. Click "Analyze Stock"

#### Method 2: Popular Stocks Selection
1. Choose a category (Technology, Finance, Healthcare, etc.)
2. Click on any stock from the grid
3. Select your analysis preferences
4. Click "Analyze Stock"

### 🌍 **International Stocks**
- **US Stocks**: Use standard tickers (AAPL, GOOGL, MSFT)
- **Indian Stocks**: Add `.NS` for NSE or `.BO` for BSE (VBL.NS, TCS.NS)
- **Other Markets**: The system will auto-suggest common variations

### 📊 **Chart Types**
- **Closing Price**: Simple line chart showing closing prices over time
- **OHLC + Volume**: Comprehensive view with all price points and trading volume
- **Volatility Analysis**: Risk assessment with daily returns and rolling volatility

## 🛠 Technical Stack

- **Backend**: Python, Flask
- **Data Source**: Yahoo Finance API (yfinance)
- **Visualization**: Matplotlib
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles

## 📁 Project Structure

```
StockAnalyser/
├── app.py                 # Flask web application
├── StockAnalysis.py       # Core stock analysis logic
├── stock_demo.py          # Command-line demo
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── .gitignore           # Git ignore rules
└── templates/
    └── index.html       # Web interface template
```

## 🔧 API Endpoints

- `GET /` - Main web interface
- `GET /api/stock-info/<ticker>` - Get stock information
- `POST /api/analyze` - Analyze stock data and generate charts

## 🎨 Features in Detail

### 🤖 **Smart Auto-Correction**
- Automatically tries common exchange suffixes
- Suggests `.NS` and `.BO` for Indian stocks
- Clear error messages with helpful suggestions

### 📱 **Responsive Design**
- Mobile-friendly interface
- Touch-optimized controls
- Adaptive layout for all screen sizes

### ⚡ **Performance Optimized**
- Efficient data fetching
- Compressed chart images
- Loading indicators and progress feedback

### 🎯 **User Experience**
- Intuitive categorized stock selection
- Real-time loading states
- Clear success/error messaging
- Professional chart styling

## 🧪 Testing

Run the command-line demo:
```bash
python stock_demo.py
```

Or test the core functionality:
```bash
python StockAnalysis.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Yahoo Finance** for providing free stock market data
- **Flask** community for the excellent web framework
- **Matplotlib** for powerful visualization capabilities

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/08pranav/StockAnalyser/issues) page
2. Create a new issue with detailed information
3. Provide steps to reproduce any bugs

## 🎯 Future Enhancements

- [ ] Real-time stock prices
- [ ] Portfolio tracking
- [ ] Technical indicators (RSI, MACD, etc.)
- [ ] Export functionality (PDF, CSV)
- [ ] Stock comparison features
- [ ] News integration
- [ ] Alerts and notifications

---

**Made with ❤️ by [Pranav](https://github.com/08pranav)**

[![GitHub stars](https://img.shields.io/github/stars/08pranav/StockAnalyser?style=social)](https://github.com/08pranav/StockAnalyser/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/08pranav/StockAnalyser?style=social)](https://github.com/08pranav/StockAnalyser/network/members)
[![GitHub issues](https://img.shields.io/github/issues/08pranav/StockAnalyser)](https://github.com/08pranav/StockAnalyser/issues)

*Analyze stocks like a pro! 📈*