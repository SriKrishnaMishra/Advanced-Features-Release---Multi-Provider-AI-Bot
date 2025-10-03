#!/usr/bin/env python3
"""
Advanced AI Q&A Bot with Multiple AI Providers
==============================================

Enhanced version of the AI Q&A Bot with support for multiple AI providers,
conversation analytics, and advanced features.

Author: Sri Krishna Mishra
Date: October 2025
"""

import os
import sys
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
import requests

# Try importing AI libraries
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

try:
    import requests
    HUGGINGFACE_AVAILABLE = True
except ImportError:
    HUGGINGFACE_AVAILABLE = False

class AIProvider:
    """Base class for AI providers"""
    def __init__(self, name: str):
        self.name = name
        self.available = False
        
    def ask(self, question: str, context: List[Dict] = None) -> str:
        raise NotImplementedError

class OpenAIProvider(AIProvider):
    """OpenAI GPT provider"""
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("OpenAI GPT-3.5")
        if api_key and OPENAI_AVAILABLE:
            try:
                self.client = OpenAI(api_key=api_key)
                self.available = True
            except Exception as e:
                print(f"OpenAI setup failed: {e}")
                self.available = False
        else:
            self.available = False
    
    def ask(self, question: str, context: List[Dict] = None) -> str:
        if not self.available:
            return "OpenAI provider not available"
        
        try:
            messages = [{"role": "system", "content": "You are a helpful AI assistant."}]
            if context:
                messages.extend(context[-10:])  # Last 10 messages for context
            messages.append({"role": "user", "content": question})
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"OpenAI error: {str(e)}"

class HuggingFaceProvider(AIProvider):
    """Hugging Face API provider"""
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("Hugging Face")
        self.api_key = api_key
        self.available = bool(api_key and HUGGINGFACE_AVAILABLE)
        self.api_url = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-large"
    
    def ask(self, question: str, context: List[Dict] = None) -> str:
        if not self.available:
            return "Hugging Face provider not available"
        
        try:
            headers = {"Authorization": f"Bearer {self.api_key}"}
            payload = {"inputs": question}
            
            response = requests.post(self.api_url, headers=headers, json=payload)
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get('generated_text', 'No response generated')
                return str(result)
            else:
                return f"Hugging Face API error: {response.status_code}"
        except Exception as e:
            return f"Hugging Face error: {str(e)}"

class DemoProvider(AIProvider):
    """Enhanced demo provider with more intelligent responses"""
    def __init__(self):
        super().__init__("Demo Mode")
        self.available = True
        self.response_templates = {
            'greeting': [
                "Hello! I'm your AI assistant running in demo mode. How can I help you today?",
                "Hi there! I'm here to help. What would you like to know?",
                "Greetings! I'm an AI assistant ready to answer your questions."
            ],
            'python': [
                "Python is a versatile, high-level programming language known for its simplicity and readability. It's excellent for beginners and widely used in web development, data science, AI, and automation.",
                "Python was created by Guido van Rossum and first released in 1991. It emphasizes code readability and allows programmers to express concepts in fewer lines of code."
            ],
            'ai': [
                "Artificial Intelligence (AI) refers to the simulation of human intelligence in machines. It includes machine learning, natural language processing, computer vision, and robotics.",
                "AI systems can learn from data, recognize patterns, make decisions, and solve problems. They're used in everything from recommendation systems to autonomous vehicles."
            ],
            'programming': [
                "Programming is the process of creating instructions for computers to follow. It involves writing code in various languages like Python, JavaScript, Java, or C++.",
                "Good programming practices include writing clean, readable code, testing thoroughly, and documenting your work."
            ],
            'default': [
                "That's an interesting question! In demo mode, I can provide general information on many topics. For more detailed and personalized responses, consider setting up an API key.",
                "I'd love to help with that! While I'm in demo mode, I can offer some insights, but full AI capabilities require an API connection.",
                "Great question! Demo mode allows me to provide helpful information on common topics. What specific aspect would you like to explore?"
            ]
        }
    
    def ask(self, question: str, context: List[Dict] = None) -> str:
        question_lower = question.lower()
        
        # Determine response category
        if any(word in question_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            category = 'greeting'
        elif any(word in question_lower for word in ['python', 'programming language']):
            category = 'python'
        elif any(word in question_lower for word in ['ai', 'artificial intelligence', 'machine learning', 'ml']):
            category = 'ai'
        elif any(word in question_lower for word in ['programming', 'coding', 'development']):
            category = 'programming'
        else:
            category = 'default'
        
        # Add some randomness to responses
        import random
        responses = self.response_templates[category]
        return random.choice(responses)

class ConversationAnalytics:
    """Analytics for conversation tracking"""
    def __init__(self):
        self.start_time = datetime.now()
        self.message_count = 0
        self.provider_usage = {}
        self.response_times = []
        self.topics = []
    
    def log_message(self, provider: str, response_time: float, question: str):
        self.message_count += 1
        self.provider_usage[provider] = self.provider_usage.get(provider, 0) + 1
        self.response_times.append(response_time)
        
        # Simple topic extraction
        question_lower = question.lower()
        if 'python' in question_lower:
            self.topics.append('Python')
        elif any(word in question_lower for word in ['ai', 'artificial intelligence', 'machine learning']):
            self.topics.append('AI/ML')
        elif 'programming' in question_lower:
            self.topics.append('Programming')
        else:
            self.topics.append('General')
    
    def get_stats(self) -> Dict[str, Any]:
        session_duration = datetime.now() - self.start_time
        avg_response_time = sum(self.response_times) / len(self.response_times) if self.response_times else 0
        
        return {
            'session_duration': str(session_duration).split('.')[0],
            'total_messages': self.message_count,
            'provider_usage': self.provider_usage,
            'average_response_time': f"{avg_response_time:.2f}s",
            'topics_discussed': list(set(self.topics)),
            'messages_per_minute': round(self.message_count / (session_duration.total_seconds() / 60), 2) if session_duration.total_seconds() > 0 else 0
        }

class AdvancedAIBot:
    """Advanced AI Q&A Bot with multiple providers and analytics"""
    
    def __init__(self):
        """Initialize the advanced bot"""
        load_dotenv()
        
        # Initialize providers
        self.providers = []
        
        # OpenAI provider
        openai_key = os.getenv('OPENAI_API_KEY')
        if openai_key:
            openai_provider = OpenAIProvider(openai_key)
            if openai_provider.available:
                self.providers.append(openai_provider)
        
        # Hugging Face provider
        hf_key = os.getenv('HUGGINGFACE_API_KEY')
        if hf_key:
            hf_provider = HuggingFaceProvider(hf_key)
            if hf_provider.available:
                self.providers.append(hf_provider)
        
        # Always add demo provider as fallback
        self.providers.append(DemoProvider())
        
        # Set current provider (prefer real AI over demo)
        self.current_provider = self.providers[0]
        
        # Initialize conversation tracking
        self.conversation_history = []
        self.analytics = ConversationAnalytics()
        
        print(f"🤖 Advanced AI Q&A Bot initialized with {len(self.providers)} providers")
        print(f"📡 Active provider: {self.current_provider.name}")
    
    def list_providers(self) -> List[str]:
        """Get list of available providers"""
        return [f"{i+1}. {provider.name} {'✅' if provider.available else '❌'}" 
                for i, provider in enumerate(self.providers)]
    
    def switch_provider(self, index: int) -> bool:
        """Switch to a different AI provider"""
        if 0 <= index < len(self.providers) and self.providers[index].available:
            self.current_provider = self.providers[index]
            print(f"🔄 Switched to: {self.current_provider.name}")
            return True
        return False
    
    def ask_question(self, question: str) -> str:
        """Ask a question using the current provider"""
        start_time = time.time()
        
        # Get response from current provider
        response = self.current_provider.ask(question, self.conversation_history)
        
        # Log the interaction
        response_time = time.time() - start_time
        self.analytics.log_message(self.current_provider.name, response_time, question)
        
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": question})
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
    
    def get_analytics(self) -> Dict[str, Any]:
        """Get conversation analytics"""
        return self.analytics.get_stats()
    
    def export_conversation(self, format: str = 'json') -> str:
        """Export conversation in different formats"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        data = {
            "timestamp": datetime.now().isoformat(),
            "provider": self.current_provider.name,
            "analytics": self.get_analytics(),
            "conversation": self.conversation_history
        }
        
        if format.lower() == 'json':
            filename = f"conversation_{timestamp}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        
        elif format.lower() == 'txt':
            filename = f"conversation_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"AI Q&A Bot Conversation Export\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Provider: {self.current_provider.name}\n")
                f.write("="*50 + "\n\n")
                
                for i, msg in enumerate(self.conversation_history):
                    if msg['role'] == 'user':
                        f.write(f"👤 You: {msg['content']}\n\n")
                    else:
                        f.write(f"🤖 AI: {msg['content']}\n\n")
                
                f.write("\n" + "="*50 + "\n")
                f.write("Session Analytics:\n")
                analytics = self.get_analytics()
                for key, value in analytics.items():
                    f.write(f"{key}: {value}\n")
        
        return filename
    
    def run(self):
        """Main bot loop with enhanced features"""
        print("🚀 Advanced AI Q&A Bot Started!")
        print("=" * 60)
        print(f"🤖 Current Provider: {self.current_provider.name}")
        print("\n💡 Available Commands:")
        print("  • 'providers' - List available AI providers")
        print("  • 'switch <number>' - Switch AI provider")
        print("  • 'analytics' - View conversation statistics")
        print("  • 'export json/txt' - Export conversation")
        print("  • 'clear' - Clear conversation history")
        print("  • 'help' - Show this help")
        print("  • 'quit' - Exit the bot")
        print("=" * 60)
        
        while True:
            try:
                user_input = input("\n❓ You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['quit', 'exit', 'bye', 'q']:
                    analytics = self.get_analytics()
                    print(f"\n📊 Session Summary:")
                    print(f"   Messages: {analytics['total_messages']}")
                    print(f"   Duration: {analytics['session_duration']}")
                    print(f"   Provider: {self.current_provider.name}")
                    print("\n👋 Thanks for using Advanced AI Q&A Bot!")
                    break
                
                elif user_input.lower() == 'providers':
                    print("\n🔌 Available Providers:")
                    for provider_info in self.list_providers():
                        print(f"   {provider_info}")
                    continue
                
                elif user_input.lower().startswith('switch '):
                    try:
                        index = int(user_input.split()[1]) - 1
                        if self.switch_provider(index):
                            print(f"✅ Successfully switched to {self.current_provider.name}")
                        else:
                            print("❌ Invalid provider or provider not available")
                    except (IndexError, ValueError):
                        print("❌ Usage: switch <number>")
                    continue
                
                elif user_input.lower() == 'analytics':
                    analytics = self.get_analytics()
                    print("\n📊 Conversation Analytics:")
                    for key, value in analytics.items():
                        print(f"   {key.replace('_', ' ').title()}: {value}")
                    continue
                
                elif user_input.lower().startswith('export '):
                    try:
                        export_format = user_input.split()[1].lower()
                        filename = self.export_conversation(export_format)
                        print(f"💾 Conversation exported to: {filename}")
                    except IndexError:
                        print("❌ Usage: export json/txt")
                    continue
                
                elif user_input.lower() == 'clear':
                    self.conversation_history = []
                    self.analytics = ConversationAnalytics()
                    print("🧹 Conversation history cleared!")
                    continue
                
                elif user_input.lower() == 'help':
                    print("\n💡 Advanced AI Q&A Bot Commands:")
                    print("   providers          - List available AI providers")
                    print("   switch <number>    - Switch to different AI provider")
                    print("   analytics          - View conversation statistics")
                    print("   export json/txt    - Export conversation in specified format")
                    print("   clear             - Clear conversation history")
                    print("   help              - Show this help message")
                    print("   quit              - Exit the application")
                    continue
                
                # Regular question
                print(f"🤖 {self.current_provider.name}: ", end="", flush=True)
                response = self.ask_question(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")

def main():
    """Main function"""
    try:
        bot = AdvancedAIBot()
        bot.run()
    except Exception as e:
        print(f"Failed to start bot: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()