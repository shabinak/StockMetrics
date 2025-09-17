# 🚀 Deployment Guide

This guide covers multiple deployment options for your Stock Metrics App.

## 🌟 Option 1: Streamlit Cloud (Recommended)

**Easiest and most popular option for Streamlit apps**

### Steps:
1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/stock-metrics-app.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Set Environment Variables** (Optional):
   - In Streamlit Cloud dashboard
   - Go to Settings → Secrets
   - Add your API keys:
   ```toml
   [secrets]
   ALPHA_VANTAGE_API_KEY = "your_key_here"
   IEX_CLOUD_API_KEY = "your_key_here"
   ```

**✅ Pros**: Free, easy, automatic updates
**❌ Cons**: Limited to Streamlit apps

---

## 🐳 Option 2: Docker Deployment

**Deploy anywhere that supports Docker**

### Local Docker:
```bash
# Build the image
docker build -t stock-metrics-app .

# Run the container
docker run -p 8501:8501 stock-metrics-app
```

### Docker Compose:
```bash
# Start the app
docker-compose up -d

# Stop the app
docker-compose down
```

### Deploy to Cloud:
- **Google Cloud Run**: `gcloud run deploy`
- **AWS ECS**: Use the Dockerfile
- **Azure Container Instances**: Deploy the image
- **DigitalOcean App Platform**: Connect GitHub repo

---

## 🚂 Option 3: Railway

**Modern deployment platform**

### Steps:
1. **Install Railway CLI**:
   ```bash
   npm install -g @railway/cli
   ```

2. **Deploy**:
   ```bash
   railway login
   railway init
   railway up
   ```

3. **Set Environment Variables**:
   ```bash
   railway variables set ALPHA_VANTAGE_API_KEY=your_key
   railway variables set IEX_CLOUD_API_KEY=your_key
   ```

**✅ Pros**: Simple, good free tier, automatic deployments
**❌ Cons**: Newer platform

---

## 🟣 Option 4: Heroku

**Classic cloud platform**

### Steps:
1. **Install Heroku CLI**:
   ```bash
   # macOS
   brew install heroku/brew/heroku
   
   # Or download from heroku.com
   ```

2. **Deploy**:
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

3. **Set Environment Variables**:
   ```bash
   heroku config:set ALPHA_VANTAGE_API_KEY=your_key
   heroku config:set IEX_CLOUD_API_KEY=your_key
   ```

**✅ Pros**: Well-established, good documentation
**❌ Cons**: No longer has free tier

---

## ☁️ Option 5: VPS/Cloud Server

**Deploy on your own server**

### Using Docker:
```bash
# On your server
git clone https://github.com/yourusername/stock-metrics-app.git
cd stock-metrics-app
docker-compose up -d
```

### Direct Python:
```bash
# On your server
git clone https://github.com/yourusername/stock-metrics-app.git
cd stock-metrics-app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py --server.port=8501 --server.address=0.0.0.0
```

### With Nginx (Reverse Proxy):
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

---

## 🔧 Environment Variables

Set these in your deployment platform:

```bash
# Optional API keys for additional data sources
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_key
IEX_CLOUD_API_KEY=your_iex_cloud_key

# Streamlit configuration
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

---

## 📊 Performance Tips

1. **Enable Caching**: Streamlit automatically caches functions
2. **Use Session State**: For better user experience
3. **Optimize Data Fetching**: Cache API responses
4. **Monitor Resources**: Check CPU/memory usage

---

## 🛠️ Troubleshooting

### Common Issues:

1. **Port Issues**:
   - Ensure port 8501 is open
   - Use `--server.port=$PORT` for cloud platforms

2. **Memory Issues**:
   - Add memory limits in Docker
   - Optimize data processing

3. **API Rate Limits**:
   - Implement caching
   - Use multiple API keys

4. **Build Failures**:
   - Check Python version compatibility
   - Verify all dependencies in requirements.txt

---

## 🎯 Recommended Deployment Path

1. **Start with Streamlit Cloud** (easiest)
2. **Move to Railway** (if you need more control)
3. **Use Docker** (for production/enterprise)

---

## 📝 Post-Deployment

1. **Test all features** on the deployed app
2. **Set up monitoring** (uptime, performance)
3. **Configure custom domain** (if needed)
4. **Set up CI/CD** for automatic deployments
5. **Monitor costs** and usage

---

**Happy Deploying! 🚀**
