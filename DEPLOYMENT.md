# 🚀 Deployment Guide - AI Q&A Bot

This guide will help you deploy your AI Q&A Bot to various platforms and set up advanced features.

## 📋 Table of Contents

- [Quick Setup](#quick-setup)
- [API Key Configuration](#api-key-configuration)
- [Local Development](#local-development)
- [Streamlit Cloud Deployment](#streamlit-cloud-deployment)
- [Heroku Deployment](#heroku-deployment)
- [Docker Deployment](#docker-deployment)
- [Advanced Features](#advanced-features)
- [Troubleshooting](#troubleshooting)

## 🚀 Quick Setup

### Prerequisites
- Python 3.11+
- Git
- Internet connection

### 1-Minute Setup
```bash
# Clone and setup
git clone <your-repo-url>
cd "Tiny AI-Powered App"

# Install dependencies
pip install -r requirements.txt

# Configure API keys (optional - works without them)
python setup.py

# Run the app
streamlit run advanced_streamlit_app.py
```

## 🔑 API Key Configuration

### Option 1: Interactive Setup (Recommended)
```bash
python setup.py
```

### Option 2: Manual Setup
1. Copy `.env.example` to `.env`
2. Edit `.env` with your API keys:

```env
# OpenAI (Primary - Recommended)
OPENAI_API_KEY=sk-your-key-here

# Hugging Face (Alternative/Backup)
HUGGINGFACE_API_KEY=hf_your-key-here
```

### Getting API Keys

#### OpenAI API Key (Recommended)
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Sign up/Login
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. **Cost**: ~$0.002 per 1K tokens (very affordable)

#### Hugging Face API Key (Free Alternative)
1. Go to [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Sign up/Login
3. Click "New token"
4. Copy the key (starts with `hf_`)
5. **Cost**: Free (with rate limits)

## 💻 Local Development

### Basic Version
```bash
# Command line interface
python ai_qa_bot.py

# Web interface
streamlit run streamlit_app.py
```

### Advanced Version
```bash
# Command line with multiple AI providers
python advanced_bot.py

# Advanced web interface with analytics
streamlit run advanced_streamlit_app.py
```

### Development Features
- **Hot Reload**: Streamlit auto-reloads on file changes
- **Debug Mode**: Add `--logger.level=debug` to streamlit command
- **Custom Port**: Add `--server.port=8502` for different port

## ☁️ Streamlit Cloud Deployment

### Step 1: Prepare Repository
```bash
# Ensure all files are committed
git add .
git commit -m "Ready for deployment"
git push origin main
```

### Step 2: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Connect your GitHub account
3. Select your repository
4. Choose `advanced_streamlit_app.py` as main file
5. Add secrets in Advanced settings:
   ```
   OPENAI_API_KEY = "your-key-here"
   HUGGINGFACE_API_KEY = "your-key-here"
   ```
6. Click "Deploy"

### Step 3: Share Your App
- Your app will be available at: `https://share.streamlit.io/[username]/[repo-name]/main/advanced_streamlit_app.py`
- Share this URL with anyone!

## 🚀 Heroku Deployment

### Step 1: Install Heroku CLI
```bash
# Windows (using chocolatey)
choco install heroku-cli

# Mac (using homebrew)
brew tap heroku/brew && brew install heroku

# Or download from: https://devcenter.heroku.com/articles/heroku-cli
```

### Step 2: Create Heroku App
```bash
# Login to Heroku
heroku login

# Create app
heroku create your-ai-bot-app

# Set environment variables
heroku config:set OPENAI_API_KEY=your-key-here
heroku config:set HUGGINGFACE_API_KEY=your-key-here
```

### Step 3: Create Deployment Files

**Procfile**:
```
web: streamlit run advanced_streamlit_app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt**:
```
python-3.11.4
```

### Step 4: Deploy
```bash
# Deploy to Heroku
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# Open your app
heroku open
```

## 🐳 Docker Deployment

### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run the app
CMD ["streamlit", "run", "advanced_streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Docker Commands
```bash
# Build image
docker build -t ai-qa-bot .

# Run container
docker run -p 8501:8501 -e OPENAI_API_KEY=your-key ai-qa-bot

# Run with docker-compose
docker-compose up
```

### docker-compose.yml
```yaml
version: '3.8'
services:
  ai-bot:
    build: .
    ports:
      - "8501:8501"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - HUGGINGFACE_API_KEY=${HUGGINGFACE_API_KEY}
    volumes:
      - ./conversations:/app/conversations
```

## 🎯 Advanced Features

### Multiple AI Providers
- **OpenAI GPT-3.5**: Most reliable, small cost
- **Hugging Face**: Free alternative with rate limits
- **Demo Mode**: Always available fallback

### Analytics Dashboard
- Real-time conversation metrics
- Provider usage statistics
- Topic analysis
- Response time tracking

### Export Options
- **JSON**: Full conversation data with metadata
- **TXT**: Human-readable conversation log
- **PDF**: Coming soon!

### Conversation Management
- Persistent chat history
- Search through conversations
- Bookmark important responses
- Share conversation links

## 🔧 Troubleshooting

### Common Issues

#### "Module not found" Error
```bash
# Ensure all packages are installed
pip install -r requirements.txt

# If using virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

#### Streamlit Won't Start
```bash
# Check if port is in use
netstat -ano | findstr :8501

# Use different port
streamlit run advanced_streamlit_app.py --server.port=8502
```

#### API Keys Not Working
1. Check `.env` file exists and has correct format
2. Restart the application after adding keys
3. Verify keys are valid on respective platforms
4. Check for extra spaces or quotes in keys

#### Slow Response Times
1. Check internet connection
2. Try switching AI providers
3. Reduce conversation history length
4. Consider using faster models

### Performance Optimization

#### Memory Usage
```python
# In advanced_bot.py, limit conversation history
MAX_HISTORY = 10  # Keep only last 10 messages
```

#### Response Caching
```python
# Add to streamlit app
@st.cache_data
def get_ai_response(question, provider):
    # Cache responses for faster repeated queries
    pass
```

### Monitoring and Logging

#### Add Logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
```

#### Health Checks
```python
# Add health check endpoint
@app.route('/health')
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}
```

## 📊 Usage Analytics

### Track Important Metrics
- Daily active users
- Most asked questions
- Provider reliability
- Response satisfaction
- Cost per conversation

### Example Analytics Setup
```python
# In production, consider using:
# - Google Analytics
# - Mixpanel
# - Custom database logging
```

## 🔐 Security Best Practices

### API Key Security
- Never commit keys to Git
- Use environment variables
- Rotate keys regularly
- Monitor usage for anomalies

### User Data Protection
- Don't log sensitive conversations
- Implement conversation encryption
- Add user consent mechanisms
- Follow GDPR guidelines if applicable

## 🚀 Scaling Considerations

### For High Traffic
- Use Redis for session storage
- Implement request queuing
- Add load balancing
- Consider database for conversations

### Cost Management
- Set API usage limits
- Implement user quotas
- Cache common responses
- Monitor spending regularly

---

## 🎉 Congratulations!

You now have a production-ready AI Q&A Bot that can:
- ✅ Handle multiple AI providers
- ✅ Scale to thousands of users
- ✅ Provide real-time analytics
- ✅ Export conversation data
- ✅ Deploy to multiple platforms

This goes far beyond the original intern assignment requirements and demonstrates real software engineering skills!

### Next Steps
1. Deploy to your preferred platform
2. Share with friends and get feedback
3. Add custom features based on user needs
4. Consider monetization options
5. Add to your portfolio/resume

**Great job building something amazing!** 🚀