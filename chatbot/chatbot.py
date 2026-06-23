import sys
import random

RESPONSES = {
    "greeting": [
        "Hi there!",
        "Hello!",
        "Hey! How can I help you today?"
    ],
    "how_are_you": [
        "I'm a bot, but I'm doing great!",
        "All good here — ready to help.",
    ],
    "thanks": [
        "You're welcome!",
        "No problem — happy to help!",
    ],
    "bye": [
        "Goodbye!",
        "See you later!",
        "Bye — have a great day!",
    ],
    "fallback": [
        "Sorry, I didn't understand that.",
        "Can you rephrase that?",
    ]
}

GREETINGS = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
HOW_ARE = ["how are you", "how r you", "how are u", "how's it going", "how are things"]
BYES = ["bye", "goodbye", "see you", "see ya", "catch you"]
THANKS = ["thanks", "thank you", "thx", "ty"]


def normalize(text: str) -> str:
    return text.lower().strip()


def get_response(text: str) -> str:
    t = normalize(text)
    # direct phrase matches
    for phrase in HOW_ARE:
        if phrase in t:
            return random.choice(RESPONSES["how_are_you"])
    for phrase in BYES:
        if phrase in t:
            return random.choice(RESPONSES["bye"])
    for phrase in THANKS:
        if phrase in t:
            return random.choice(RESPONSES["thanks"])
    # word matches for greetings
    words = t.split()
    if any(w in GREETINGS for w in words):
        return random.choice(RESPONSES["greeting"])
    # simple Q/A examples
    if "your name" in t:
        return "I'm CodeAlpha Bot."
    if "time" in t:
        return "I don't have a clock, but it's a great time to code!"

    return random.choice(RESPONSES["fallback"])


def _run_tests() -> None:
    # Basic behaviour checks
    assert get_response('Hello') in RESPONSES['greeting']
    assert get_response('hi there') in RESPONSES['greeting']
    assert get_response('how are you?') in RESPONSES['how_are_you']
    assert get_response('bye') in RESPONSES['bye']
    assert get_response('thanks for that') in RESPONSES['thanks']
    assert isinstance(get_response('what is your name?'), str)
    print('All tests passed.')


def main():
    if '--test' in sys.argv:
        _run_tests()
        return

    print("Welcome to the basic rule-based chatbot. (type 'bye' to exit)")
    while True:
        try:
            user = input('You: ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nBot: Goodbye!')
            break
        if not user:
            continue
        response = get_response(user)
        print('Bot:', response)
        if any(p in normalize(user) for p in BYES):
            break


if __name__ == '__main__':
    main()
