#!/usr/bin/env python3
"""
Test Suite for AI Q&A Bot
=========================

Simple tests to validate the core functionality of the AI Q&A Bot.
Run with: python test_bot.py

Author: Sri Krishna Mishra
Date: October 2025
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ai_qa_bot import AIQABot

def test_bot_initialization():
    """Test that the bot initializes correctly"""
    print("🧪 Testing bot initialization...")
    try:
        bot = AIQABot()
        assert bot is not None
        print("✅ Bot initialization successful")
        return True
    except Exception as e:
        print(f"❌ Bot initialization failed: {e}")
        return False

def test_demo_mode():
    """Test demo mode responses"""
    print("🧪 Testing demo mode...")
    try:
        bot = AIQABot()
        
        # Test various demo responses
        test_questions = [
            ("hello", "Hello"),
            ("what is python", "Python"),
            ("how are you", "doing great"),
            ("random question", "interesting question")
        ]
        
        for question, expected_word in test_questions:
            response = bot.get_demo_response(question)
            assert expected_word.lower() in response.lower(), f"Expected '{expected_word}' in response to '{question}'"
        
        print("✅ Demo mode tests passed")
        return True
    except Exception as e:
        print(f"❌ Demo mode tests failed: {e}")
        return False

def test_conversation_history():
    """Test conversation history functionality"""
    print("🧪 Testing conversation history...")
    try:
        bot = AIQABot()
        
        # Initially empty
        assert len(bot.conversation_history) == 0
        
        # Ask a question (in demo mode)
        response = bot.ask_question("Hello")
        assert response is not None
        assert len(response) > 0
        
        print("✅ Conversation history tests passed")
        return True
    except Exception as e:
        print(f"❌ Conversation history tests failed: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("🚀 Starting AI Q&A Bot Test Suite")
    print("=" * 50)
    
    tests = [
        test_bot_initialization,
        test_demo_mode,  
        test_conversation_history
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            print()
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {e}")
            print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The bot is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the implementation.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)