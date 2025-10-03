#!/usr/bin/env python3
"""
Advanced Streamlit AI Q&A Bot
============================

Enhanced web interface with multiple AI providers, analytics dashboard,
and advanced features for the AI Q&A Bot.

Author: Sri Krishna Mishra
Date: October 2025
"""

import streamlit as st
import os
import json
import time
from datetime import datetime, timedelta
from dotenv import load_dotenv
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Import the advanced bot classes
import sys
sys.path.append('.')
from advanced_bot import AdvancedAIBot, ConversationAnalytics

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="Advanced AI Q&A Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .provider-status {
        padding: 0.5rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid;
    }
    .provider-active {
        background-color: #E8F5E8;
        border-color: #4CAF50;
        color: #2E7D32;
    }
    .provider-inactive {
        background-color: #FFEBEE;
        border-color: #F44336;
        color: #C62828;
    }
    .analytics-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        margin: 0;
    }
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        margin: 0;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 15px;
        animation: fadeIn 0.3s ease-in;
    }
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 2rem;
    }
    .bot-message {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        margin-right: 2rem;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .feature-highlight {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 1rem 0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'advanced_bot' not in st.session_state:
        st.session_state.advanced_bot = AdvancedAIBot()
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'session_start' not in st.session_state:
        st.session_state.session_start = datetime.now()

def display_provider_status():
    """Display current AI provider status"""
    bot = st.session_state.advanced_bot
    
    st.subheader("🔌 AI Provider Status")
    
    for i, provider in enumerate(bot.providers):
        status_class = "provider-active" if provider.available else "provider-inactive"
        status_icon = "✅" if provider.available else "❌"
        active_indicator = "🔥 ACTIVE" if provider == bot.current_provider else ""
        
        st.markdown(f"""
        <div class="provider-status {status_class}">
            {status_icon} <strong>{provider.name}</strong> {active_indicator}
        </div>
        """, unsafe_allow_html=True)

def display_analytics_dashboard():
    """Display analytics dashboard"""
    if not st.session_state.messages:
        st.info("Start a conversation to see analytics!")
        return
    
    analytics = st.session_state.advanced_bot.get_analytics()
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="analytics-card">
            <p class="metric-value">{analytics['total_messages']}</p>
            <p class="metric-label">Total Messages</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="analytics-card">
            <p class="metric-value">{analytics['session_duration']}</p>
            <p class="metric-label">Session Duration</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="analytics-card">
            <p class="metric-value">{analytics['average_response_time']}</p>
            <p class="metric-label">Avg Response Time</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="analytics-card">
            <p class="metric-value">{analytics['messages_per_minute']}</p>
            <p class="metric-label">Messages/Minute</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Provider usage chart
    if analytics['provider_usage']:
        st.subheader("📊 Provider Usage")
        
        df_provider = pd.DataFrame(list(analytics['provider_usage'].items()), 
                                 columns=['Provider', 'Usage'])
        
        fig = px.pie(df_provider, values='Usage', names='Provider', 
                    title="AI Provider Usage Distribution")
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)
    
    # Topics discussed
    if analytics['topics_discussed']:
        st.subheader("💬 Topics Discussed")
        topics_df = pd.DataFrame({'Topic': analytics['topics_discussed'], 
                                'Count': [analytics['topics_discussed'].count(topic) 
                                        for topic in set(analytics['topics_discussed'])]})
        
        fig = px.bar(topics_df, x='Topic', y='Count', 
                    title="Discussion Topics", color='Count')
        st.plotly_chart(fig, use_container_width=True)

def main():
    """Main Streamlit app"""
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🚀 Advanced AI Q&A Bot</h1>', unsafe_allow_html=True)
    
    # Feature highlight
    st.markdown("""
    <div class="feature-highlight">
        <h3>🌟 Enhanced Features</h3>
        <p>Multiple AI Providers • Real-time Analytics • Export Options • Advanced UI</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🎛️ Control Panel")
        
        # Provider selection
        st.subheader("🤖 AI Provider")
        bot = st.session_state.advanced_bot
        provider_names = [p.name for p in bot.providers if p.available]
        
        if provider_names:
            selected_provider = st.selectbox(
                "Choose AI Provider:",
                provider_names,
                index=[p.name for p in bot.providers if p.available].index(bot.current_provider.name)
            )
            
            # Switch provider if changed
            for i, provider in enumerate(bot.providers):
                if provider.name == selected_provider and provider != bot.current_provider:
                    bot.switch_provider(i)
                    st.rerun()
        
        display_provider_status()
        
        st.markdown("---")
        
        # Analytics toggle
        show_analytics = st.checkbox("📊 Show Analytics Dashboard", value=False)
        
        # Export options
        st.subheader("💾 Export Conversation")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📄 Export JSON") and st.session_state.messages:
                filename = bot.export_conversation('json')
                st.success(f"Exported to {filename}")
        
        with col2:
            if st.button("📝 Export TXT") and st.session_state.messages:
                filename = bot.export_conversation('txt')
                st.success(f"Exported to {filename}")
        
        # Clear conversation
        if st.button("🧹 Clear Conversation"):
            st.session_state.messages = []
            st.session_state.advanced_bot.conversation_history = []
            st.session_state.advanced_bot.analytics = ConversationAnalytics()
            st.rerun()
        
        st.markdown("---")
        
        # Quick actions
        st.subheader("⚡ Quick Actions")
        example_questions = [
            "What is machine learning?",
            "Explain Python programming",
            "How does AI work?",
            "Tell me about web development"
        ]
        
        for question in example_questions:
            if st.button(f"💡 {question[:20]}...", key=question):
                st.session_state.example_question = question
    
    # Main content area
    if show_analytics:
        st.header("📊 Analytics Dashboard")
        display_analytics_dashboard()
        st.markdown("---")
    
    # Chat interface
    st.header("💬 Chat Interface")
    
    # Display chat history with enhanced styling
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>👤 You:</strong> {message['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            provider_name = message.get('provider', 'AI')
            st.markdown(f"""
            <div class="chat-message bot-message">
                <strong>🤖 {provider_name}:</strong> {message['content']}
            </div>
            """, unsafe_allow_html=True)
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>👤 You:</strong> {prompt}
        </div>
        """, unsafe_allow_html=True)
        
        # Get AI response with loading animation
        with st.spinner(f"🤖 {bot.current_provider.name} is thinking..."):
            response = bot.ask_question(prompt)
        
        # Add AI response with provider info
        st.session_state.messages.append({
            "role": "assistant", 
            "content": response,
            "provider": bot.current_provider.name
        })
        
        # Display AI response
        st.markdown(f"""
        <div class="chat-message bot-message">
            <strong>🤖 {bot.current_provider.name}:</strong> {response}
        </div>
        """, unsafe_allow_html=True)
        
        st.rerun()
    
    # Handle example questions
    if 'example_question' in st.session_state:
        prompt = st.session_state.example_question
        del st.session_state.example_question
        
        # Process example question
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.spinner(f"🤖 {bot.current_provider.name} is thinking..."):
            response = bot.ask_question(prompt)
        
        st.session_state.messages.append({
            "role": "assistant", 
            "content": response,
            "provider": bot.current_provider.name
        })
        
        st.rerun()
    
    # Welcome message for new users
    if not st.session_state.messages:
        st.markdown("""
        ### 🚀 Welcome to Advanced AI Q&A Bot!
        
        **New Features:**
        - 🔄 **Multiple AI Providers**: Switch between OpenAI, Hugging Face, and Demo mode
        - 📊 **Real-time Analytics**: Track your conversation patterns and statistics
        - 💾 **Export Options**: Save conversations in JSON or TXT format
        - 🎨 **Enhanced UI**: Beautiful animations and improved user experience
        
        **Getting Started:**
        1. Choose your preferred AI provider from the sidebar
        2. Ask any question in the chat box below
        3. Use quick action buttons for common questions
        4. Enable analytics dashboard to see conversation insights
        
        **Pro Tips:**
        - Try switching between different AI providers to compare responses
        - Use the analytics dashboard to track your learning journey
        - Export important conversations for future reference
        """)
        
        # Show feature demonstration
        st.info("💡 **Pro Tip**: Enable the Analytics Dashboard in the sidebar to see real-time statistics about your conversation!")

if __name__ == "__main__":
    main()