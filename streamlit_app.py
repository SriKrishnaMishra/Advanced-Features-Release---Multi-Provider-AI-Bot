#!/usr/bin/env python3
"""
AI Q&A Bot - Streamlit Web Interface
====================================

A beautiful web interface for the AI Q&A Bot using Streamlit.
This provides a user-friendly way to interact with the AI assistant.

Author: Sri Krishna Mishra
Date: October 2025
"""

import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from datetime import datetime
import time

# Load environment variables
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="AI Q&A Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
    }
    .user-message {
        background-color: #E3F2FD;
        border-left: 4px solid #1E88E5;
        color: #0D47A1;
    }
    .bot-message {
        background-color: #F1F8E9;
        border-left: 4px solid #4CAF50;
        color: #1B5E20;
    }
    .user-message strong {
        color: #1565C0;
    }
    .bot-message strong {
        color: #2E7D32;
    }
    .demo-warning {
        background-color: #FFF3E0;
        border: 2px solid #FF9800;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #E65100;
        font-weight: 500;
    }
    .demo-warning strong {
        color: #BF360C;
    }
</style>
""", unsafe_allow_html=True)

class StreamlitAIBot:
    """Streamlit version of the AI Q&A Bot"""
    
    def __init__(self):
        """Initialize the bot"""
        self.api_key = os.getenv('OPENAI_API_KEY')
        
        if self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
                self.demo_mode = False
            except Exception as e:
                st.error(f"Error connecting to OpenAI: {e}")
                self.demo_mode = True
                self.client = None
        else:
            self.demo_mode = True
            self.client = None
    
    def get_demo_response(self, question):
        """Generate demo responses when API is not available"""
        demo_responses = {
            "hello": "Hello! I'm an AI assistant. I'd love to help you, but I'm currently running in demo mode since no OpenAI API key was provided.",
            "how are you": "I'm doing great! I'm an AI, so I don't have feelings, but I'm ready to help answer your questions!",
            "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's great for beginners and widely used in web development, data science, and AI!",
            "weather": "I'd love to tell you about the weather, but I don't have access to real-time data in demo mode. With a proper API connection, I could help with weather information!",
            "streamlit": "Streamlit is an amazing Python framework for building web apps! It's what's powering this interface right now. It makes it super easy to create beautiful data science and AI applications.",
            "machine learning": "Machine Learning is a subset of AI that enables computers to learn and make decisions from data without being explicitly programmed. It's used in everything from recommendation systems to autonomous vehicles!",
            "default": "That's an interesting question! In demo mode, I can only provide limited responses. With an OpenAI API key, I could give you much more detailed and helpful answers!"
        }
        
        question_lower = question.lower()
        for key in demo_responses:
            if key in question_lower:
                return demo_responses[key]
        
        return demo_responses["default"]
    
    def ask_question(self, question):
        """Send a question to the AI and get a response"""
        if self.demo_mode:
            # Simulate thinking time
            time.sleep(1)
            return self.get_demo_response(question)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant. Provide clear, concise, and helpful answers. Keep responses conversational and engaging."},
                    {"role": "user", "content": question}
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return f"❌ Sorry, I encountered an error: {str(e)}"

def main():
    """Main Streamlit app"""
    
    # Initialize the bot
    if 'bot' not in st.session_state:
        st.session_state.bot = StreamlitAIBot()
    
    # Initialize chat history
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    # Header
    st.markdown('<h1 class="main-header">🤖 AI Q&A Bot</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.write("This is a simple AI-powered Q&A bot built with Python and Streamlit.")
        
        if st.session_state.bot.demo_mode:
            st.warning("🔧 **Demo Mode Active**\n\nThe bot is running with pre-defined responses. Add your OpenAI API key to .env file for full AI functionality.")
            st.markdown("""
            <div class="demo-warning">
                <strong>� To enable full AI functionality:</strong><br>
                1. Get an API key from <a href="https://platform.openai.com/api-keys" target="_blank">OpenAI</a><br>
                2. Create a .env file in the project directory<br>
                3. Add: OPENAI_API_KEY=your_key_here<br>
                4. Restart the application
            </div>
            """, unsafe_allow_html=True)
        else:
            st.success("✅ Connected to OpenAI API")
        
        st.markdown("---")
        
        # Features
        st.header("✨ Features")
        features = [
            "💬 Interactive chat interface",
            "🧠 AI-powered responses",
            "💾 Conversation history",
            "🎨 Beautiful UI",
            "📱 Mobile-friendly"
        ]
        for feature in features:
            st.write(feature)
        
        st.markdown("---")
        
        # Clear conversation button
        if st.button("🧹 Clear Conversation"):
            st.session_state.messages = []
            st.rerun()
        
        # Save conversation button
        if st.button("💾 Save Conversation") and st.session_state.messages:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            conversation_data = {
                "timestamp": datetime.now().isoformat(),
                "messages": st.session_state.messages
            }
            
            # Convert to JSON for download
            json_str = json.dumps(conversation_data, indent=2, ensure_ascii=False)
            st.download_button(
                label="⬇️ Download Conversation",
                data=json_str,
                file_name=f"conversation_{timestamp}.json",
                mime="application/json"
            )
    
    # Main chat interface
    st.markdown("### 💬 Chat with the AI")
    
    # Display chat history
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>👤 You:</strong> {message['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-message bot-message">
                <strong>🤖 AI:</strong> {message['content']}
            </div>
            """, unsafe_allow_html=True)
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>👤 You:</strong> {prompt}
        </div>
        """, unsafe_allow_html=True)
        
        # Get AI response
        with st.spinner("🤖 Thinking..."):
            response = st.session_state.bot.ask_question(prompt)
        
        # Add AI response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Display AI response
        st.markdown(f"""
        <div class="chat-message bot-message">
            <strong>🤖 AI:</strong> {response}
        </div>
        """, unsafe_allow_html=True)
        
        # Rerun to update the display
        st.rerun()
    
    # Instructions for first-time users
    if not st.session_state.messages:
        st.markdown("""
        ### 🚀 Getting Started
        
        Welcome to the AI Q&A Bot! Here are some things you can try:
        
        - **Ask questions**: "What is machine learning?"
        - **Get explanations**: "How does Python work?"
        - **Casual chat**: "Hello, how are you?"
        - **Technical help**: "Explain REST APIs"
        
        Simply type your question in the chat box below and press Enter!
        """)
        
        # Example questions as buttons
        st.markdown("### 💡 Try these examples:")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("What is Python?"):
                st.session_state.example_question = "What is Python?"
        
        with col2:
            if st.button("How does AI work?"):
                st.session_state.example_question = "How does AI work?"
        
        with col3:
            if st.button("Tell me about Streamlit"):
                st.session_state.example_question = "Tell me about Streamlit"
        
        # Handle example questions
        if 'example_question' in st.session_state:
            prompt = st.session_state.example_question
            del st.session_state.example_question
            
            # Add user message
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Get AI response
            with st.spinner("🤖 Thinking..."):
                response = st.session_state.bot.ask_question(prompt)
            
            # Add AI response
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            st.rerun()

if __name__ == "__main__":
    main()