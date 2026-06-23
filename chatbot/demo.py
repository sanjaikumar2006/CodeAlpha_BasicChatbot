import sys
from pathlib import Path

# Ensure the chatbot module (chatbot.py in this folder) is importable
sys.path.insert(0, str(Path(__file__).resolve().parent))
from chatbot import get_response

sample_messages = [
    "Hello",
    "Hi, how are you?",
    "What is your name?",
    "Can you tell me the time?",
    "Thanks for your help",
    "Bye"
]

print("Demo conversation:\n")
for msg in sample_messages:
    print('You:', msg)
    resp = get_response(msg)
    print('Bot:', resp)
    print()
