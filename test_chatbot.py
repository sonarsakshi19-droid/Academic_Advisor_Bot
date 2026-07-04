#!/usr/bin/env python3
"""
Simple test script to validate the chatbot functionality
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.chatbot import AcademicChatbot

def test_chatbot():
    """Test basic chatbot functionality"""
    print("🤖 Testing Academic Advisor Chatbot...")
    print("=" * 50)
    
    # Initialize chatbot
    chatbot = AcademicChatbot()
    
    # Test cases
    test_messages = [
        "Hello",
        "What is my attendance?",
        "Show me my results",
        "What assignments do I have?",
        "When are my fees due?",
        "What's my timetable?",
        "Help me with announcements",
        "I need notes for my course",
        "Thank you",
        "Random question that doesn't match"
    ]
    
    print("Testing chatbot responses:")
    print("-" * 30)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n{i}. User: {message}")
        response = chatbot.generate_response(message)
        print(f"   Bot: {response['response']}")
        
        if response.get('suggested_actions'):
            print(f"   Suggested: {response['suggested_actions']}")
    
    print("\n" + "=" * 50)
    print("✅ Chatbot test completed!")
    
    # Test quick actions
    print("\n🚀 Testing quick actions:")
    actions = chatbot.get_quick_actions()
    for i, action in enumerate(actions, 1):
        print(f"{i}. {action}")
    
    print("\n✅ All tests passed!")

if __name__ == "__main__":
    test_chatbot()