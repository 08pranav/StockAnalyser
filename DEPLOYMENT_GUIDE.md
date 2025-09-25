# 🚀 Complete StockAnalyser Deployment Guide

## 📋 Prerequisites
- GitHub account
- Git installed on your machine
- Python 3.7+ installed

## 🎯 Step 1: Create GitHub Repository

### Option A: Using GitHub Web Interface (Recommended)
1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Set repository name: **`StockAnalyser`**
5. Add description: **"A comprehensive web-based stock analysis application with interactive charts and real-time data"**
6. Make it **Public** (recommended for portfolio)
7. **DO NOT** check "Initialize with README" (we already have one)
8. **DO NOT** add .gitignore or license (we have them)
9. Click **"Create repository"**

### Option B: Using GitHub CLI (if you have it installed)
```bash
gh repo create StockAnalyser --public --description "A comprehensive web-based stock analysis application"
```

## 🚀 Step 2: Push to GitHub

```bash
# Navigate to your project directory
cd /Users/pranavkoradiya/Desktop/SEM3/StockAnalyser

# Push to GitHub (the remote is already set)
git push -u origin main
```

If you get authentication errors, you might need to:
1. **Use Personal Access Token** instead of password
2. **Configure Git credentials:**
   ```bash
   git config --global user.name "08pranav"
   git config --global user.email "your-email@example.com"
   ```

## 💻 Step 3: Local Development Setup

### Option A: Automatic Setup (Recommended)
```bash
# For macOS/Linux
cd /Users/pranavkoradiya/Desktop/SEM3/StockAnalyser
./setup.sh

# For Windows
setup.bat
```

### Option B: Manual Setup
```bash
# Navigate to project directory
cd /Users/pranavkoradiya/Desktop/SEM3/StockAnalyser

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 🖥️ Step 4: Run the Application

### Web Application (Recommended)
```bash
# Make sure you're in the project directory and virtual environment is active
cd /Users/pranavkoradiya/Desktop/SEM3/StockAnalyser
source venv/bin/activate

# Run the Flask web app
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

### Command Line Demo
```bash
# Interactive command-line version
python StockAnalysis.py

# Quick demo
python stock_demo.py
```

## 🌐 Step 5: Deployment Options

### 1. 🔥 **Vercel (Recommended - Free)**
Best for this Flask app with simple setup:

```bash
# Install Vercel CLI
npm install -g vercel

# Create vercel.json in your project root
```

Create `vercel.json`:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

Deploy:
```bash
vercel --prod
```

### 2. 🚀 **Heroku (Free Tier)**
```bash
# Install Heroku CLI, then:
heroku create stockanalyser-app
git push heroku main
```

Create `Procfile`:
```
web: python app.py
```

### 3. ☁️ **Railway (Modern Alternative)**
1. Go to [Railway.app](https://railway.app)
2. Connect your GitHub repository
3. Deploy automatically

### 4. 🐳 **Docker Deployment**
Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t stockanalyser .
docker run -p 5000:5000 stockanalyser
```

## 🛠️ Step 6: Production Configuration

### Environment Variables
Create `.env` file:
```env
FLASK_ENV=production
PORT=5000
```

### Update app.py for production:
```python
import os
from flask import Flask

app = Flask(__name__)

# ... your existing code ...

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

## 📱 Step 7: Share Your Project

### GitHub Repository Features
- ⭐ **Star your own repo** to make it visible
- 📝 **Add topics/tags**: `python`, `flask`, `stock-analysis`, `data-visualization`
- 🎯 **Enable GitHub Pages** for documentation
- 📋 **Create releases** for version management

### Portfolio Integration
Add to your portfolio with:
- 🔗 **Live Demo Link** (from Vercel/Heroku)
- 📸 **Screenshots** of the web interface
- 🎥 **Demo GIF** showing the app in action
- 📊 **Technical Stack** highlights

## 🚨 Troubleshooting

### Git Push Issues
```bash
# If authentication fails, use personal access token
git remote set-url origin https://your-username:your-token@github.com/08pranav/StockAnalyser.git

# Or use SSH
git remote set-url origin git@github.com:08pranav/StockAnalyser.git
```

### Python Issues
```bash
# Check Python version
python --version

# Reinstall requirements
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Port Issues
```bash
# Kill any process using port 5000
lsof -ti:5000 | xargs kill -9

# Or use a different port
python app.py --port 5001
```

## 🎉 Success Checklist

- [ ] ✅ Repository created on GitHub
- [ ] ✅ Code pushed successfully
- [ ] ✅ Virtual environment created
- [ ] ✅ Dependencies installed
- [ ] ✅ App runs locally (http://127.0.0.1:5000)
- [ ] ✅ All features working (stock analysis, charts)
- [ ] ✅ Deployed to cloud platform
- [ ] ✅ Live demo URL working
- [ ] ✅ Added to portfolio/resume

## 🎯 Your URLs
- **GitHub Repository**: https://github.com/08pranav/StockAnalyser
- **Local Development**: http://127.0.0.1:5000
- **Production URL**: (will be available after deployment)

---

**Happy Stock Analyzing! 📈🚀**