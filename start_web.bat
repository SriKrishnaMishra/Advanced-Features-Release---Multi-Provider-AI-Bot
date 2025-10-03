@echo off
echo 🚀 Starting AI Q&A Bot Web Interface...
echo.
echo If this is your first time running the bot:
echo 1. Make sure you have an OpenAI API key
echo 2. Run: python setup.py
echo.
echo Starting in 3 seconds...
timeout /t 3 /nobreak > nul
streamlit run streamlit_app.py