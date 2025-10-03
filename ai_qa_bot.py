#!/usr/bin/env python3
"""
AI Q&A Bot - A Simple Command-Line AI Assistant
==============================================

This is a simple AI-powered question and answering bot that uses OpenAI's API
to provide intelligent responses to user questions.

Author: Sri Krishna Mishra
Date: October 2025
"""

import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
import json
from datetime import datetime

class AIQABot:
    """A simple AI Q&A bot using OpenAI's API"""
    
    def __init__(self):
        """Initialize the bot with API configuration"""
        load_dotenv()
        self.api_key = os.getenv('OPENAI_API_KEY')
        
        if not self.api_key:
            print("⚠️  Warning: No OpenAI API key found!")
            print("This bot will run in demo mode with mock responses.")
            print("To use real AI, create a .env file with: OPENAI_API_KEY=your_key_here")
            self.demo_mode = True
            self.client = None
        else:
            try:
                self.client = OpenAI(api_key=self.api_key)
                self.demo_mode = False
                print("✅ Connected to OpenAI API successfully!")
            except Exception as e:
                print(f"❌ Error connecting to OpenAI: {e}")
                print("Running in demo mode...")
                self.demo_mode = True
                self.client = None
        
        self.conversation_history = []
        
    def get_demo_response(self, question):
        """Generate demo responses when API is not available"""
        demo_responses = {
            "hello": "Hello! I'm an AI assistant. I'd love to help you, but I'm currently running in demo mode since no OpenAI API key was provided.",
            "how are you": "I'm doing great! I'm an AI, so I don't have feelings, but I'm ready to help answer your questions!",
            "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's great for beginners and widely used in web development, data science, and AI!",
            "weather": "I'd love to tell you about the weather, but I don't have access to real-time data in demo mode. With a proper API connection, I could help with weather information!",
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
            return self.get_demo_response(question)
        
        try:
            # Add the question to conversation history
            self.conversation_history.append({"role": "user", "content": question})
            
            # Create the API request
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant. Provide clear, concise, and helpful answers."},
                    *self.conversation_history
                ],
                max_tokens=500,
                temperature=0.7
            )
            
            answer = response.choices[0].message.content.strip()
            
            # Add the response to conversation history
            self.conversation_history.append({"role": "assistant", "content": answer})
            
            return answer
            
        except Exception as e:
            return f"❌ Sorry, I encountered an error: {str(e)}"
    
    def save_conversation(self):
        """Save the conversation to a file"""
        if not self.conversation_history:
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"conversation_{timestamp}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    "timestamp": datetime.now().isoformat(),
                    "conversation": self.conversation_history
                }, f, indent=2, ensure_ascii=False)
            print(f"💾 Conversation saved to {filename}")
        except Exception as e:
            print(f"❌ Error saving conversation: {e}")
    
    def run(self):
        """Main bot loop"""
        print("🤖 AI Q&A Bot Started!")
        print("=" * 50)
        if self.demo_mode:
            print("🔧 Running in DEMO MODE - Get an OpenAI API key for full functionality")
        print("💡 Type 'quit', 'exit', or 'bye' to end the conversation")
        print("💡 Type 'save' to save your conversation")
        print("💡 Type 'clear' to clear conversation history")
        print("=" * 50)
        
        while True:
            try:
                # Get user input
                question = input("\n❓ You: ").strip()
                
                # Check for exit commands
                if question.lower() in ['quit', 'exit', 'bye', 'q']:
                    print("\n👋 Thanks for chatting! Goodbye!")
                    break
                
                # Check for save command
                if question.lower() == 'save':
                    self.save_conversation()
                    continue
                
                # Check for clear command
                if question.lower() == 'clear':
                    self.conversation_history = []
                    print("🧹 Conversation history cleared!")
                    continue
                
                # Skip empty questions
                if not question:
                    print("Please ask a question!")
                    continue
                
                # Get AI response
                print("🤖 AI: ", end="", flush=True)
                response = self.ask_question(question)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")
                print("Please try again!")

def main():
    """Main function to run the AI Q&A Bot"""
    print("🚀 Starting AI Q&A Bot...")
    bot = AIQABot()
    bot.run()

if __name__ == "__main__":
    main()