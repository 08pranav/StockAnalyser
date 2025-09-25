# 📈 Stock Analysis Dashboard

A beautiful web-based frontend for stock market analysis with interactive charts and comprehensive data visualization.

## 🚀 Features

### 📊 **Multiple Analysis Types**
- **Closing Price Charts**: Track stock price trends over time
- **OHLC Analysis**: Open, High, Low, Close prices with volume
- **Volatility Analysis**: Risk assessment with daily returns and rolling volatility

### 🎯 **User-Friendly Interface**
- **Manual Input**: Enter any stock ticker symbol (AAPL, GOOGL, etc.)
- **Popular Stocks**: Choose from 50+ pre-selected stocks across 5 categories:
  - 💻 Technology (AAPL, GOOGL, MSFT, NVDA, TSLA, etc.)
  - 💰 Finance (JPM, BAC, V, MA, etc.)
  - 🏥 Healthcare (JNJ, UNH, PFE, etc.)
  - 🛒 Consumer (KO, WMT, MCD, etc.)
  - ⚡ Energy (XOM, CVX, etc.)

### ⏰ **Flexible Time Periods**
- 1 Month, 3 Months, 6 Months
- 1 Year, 2 Years, 5 Years
- Maximum available data

### 📈 **Rich Data Display**
- Company information (name, sector, market cap, P/E ratio)
- 52-week high/low prices
- Statistical summaries (mean, min, max, standard deviation)
- Beautiful, interactive charts

## 🛠 **How to Run**

### 1. Start the Web Server
```bash
cd /Users/pranavkoradiya/Desktop/SEM3
/Users/pranavkoradiya/Desktop/SEM3/.venv/bin/python app.py
```

### 2. Open Your Browser
Navigate to: `http://127.0.0.1:5000`

### 3. Analyze Stocks!
- **Option 1**: Type a stock ticker in the input field
- **Option 2**: Click on popular stocks from the categorized list
- Select your preferred time period and chart type
- Click "Analyze Stock" to get instant results!

## 🎨 **Interface Highlights**

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern UI**: Beautiful gradients, smooth animations, and intuitive layout
- **Real-time Data**: Fetches live stock market data via Yahoo Finance API
- **Interactive Elements**: Hover effects, loading indicators, and error handling
- **Professional Charts**: High-quality matplotlib visualizations

## 📱 **Mobile Friendly**

The interface automatically adapts to smaller screens:
- Stacked layout on mobile devices
- Touch-friendly buttons and controls
- Optimized chart viewing

## 🔧 **Technical Stack**

- **Backend**: Python Flask
- **Data Source**: Yahoo Finance (yfinance)
- **Visualization**: Matplotlib
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with modern design principles

## 💡 **Example Usage**

1. **Quick Analysis**: Click "AAPL" from Technology stocks → Select "1 Year" → Choose "Closing Price" → Click "Analyze"
2. **Custom Stock**: Type "TSLA" in input field → Select "6 Months" → Choose "Volatility Analysis" → Click "Analyze"
3. **Comprehensive View**: Select any stock → Choose "OHLC + Volume" to see complete price action

## 📊 **Data Provided**

- **Stock Information**: Company name, sector, current price, market cap
- **Price Charts**: Interactive visualizations of stock performance
- **Statistical Analysis**: Mean, min, max, standard deviation for OHLC data
- **Volume Analysis**: Trading volume trends
- **Volatility Metrics**: Risk assessment and daily return analysis

## 🎯 **Perfect For**

- 📚 **Learning**: Understanding stock market concepts
- 📈 **Analysis**: Quick stock performance evaluation
- 💼 **Research**: Comparing different stocks and time periods
- 🏫 **Education**: Teaching financial literacy concepts

---

**Enjoy analyzing stocks with your beautiful new dashboard! 🚀**