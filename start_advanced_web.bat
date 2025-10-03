@echo off
echo 🚀 Starting Advanced AI Q&A Bot Web Interface...
echo.
echo ✨ New Features:
echo   - Multiple AI Providers (OpenAI, Hugging Face, Demo)
echo   - Real-time Analytics Dashboard
echo   - Export Conversations (JSON/TXT)
echo   - Enhanced UI with Animations
echo.
echo If this is your first time:
echo 1. Run: python setup.py (to configure API keys)
echo 2. Check DEPLOYMENT.md for full setup guide
echo.
echo Starting in 3 seconds...
timeout /t 3 /nobreak > nul
streamlit run advanced_streamlit_app.py