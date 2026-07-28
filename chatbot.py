"""
DecodeLabs - Project 1: Rule-Based AI Chatbot
Batch 2026

Goal: A simple rule-based chatbot that responds to predefined user
inputs using dictionary lookups (not if-elif ladders), runs in a
continuous loop, and exits cleanly on command.
"""

import random

# ---------------------------------------------------------
# KNOWLEDGE BASE
# A dictionary of intents -> possible responses.
# Using a dict gives O(1) lookup instead of an O(n) if-elif ladder.
# ---------------------------------------------------------
responses = {
    "hello": ["Hi there! How can I help you today?", "Hey! Good to see you."],
    "hi": ["Hello!", "Hi! What's on your mind?"],
    "how are you": ["I'm just a bunch of if-else logic, but I'm doing great!",
                     "Running smoothly, thanks for asking!"],
    "what is your name": ["I'm ByteBot, your friendly rule-based assistant.",
                           "You can call me ByteBot."],
    "what can you do": ["Right now I can chat using simple rules — greetings, "
                         "small talk, and a few fun facts!"],
    "bye": ["Goodbye! Have a great day.", "See you later!"],
    "thank you": ["You're welcome!", "Anytime!"],
    "thanks": ["No problem!", "Happy to help!"],
    "who made you": ["I was built as part of the DecodeLabs AI Engineer Project 1."],
    "help": ["Try saying: hello, how are you, what is your name, "
              "what can you do, thanks, or bye."],
}

# Words that terminate the program (the "kill command")
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}

# Default fallback for anything not recognized
FALLBACK_RESPONSES = [
    "I do not understand that yet. Try 'help' to see what I know.",
    "Hmm, I'm not trained on that. Could you rephrase?",
]


def sanitize(raw_input: str) -> str:
    """Phase 1: Input & Sanitization — normalize case and whitespace."""
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    """Phase 2: Process — dictionary lookup with atomic fallback via .get()."""
    if user_input in responses:
        return random.choice(responses[user_input])
    return random.choice(FALLBACK_RESPONSES)


def main():
    print("ByteBot: Hello! I'm your rule-based chatbot. Type 'exit' or 'bye' to quit.")

    # THE HEARTBEAT: the infinite loop that keeps the bot "alive"
    # until the kill command is received.
    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        # Exit strategy: clean break command
        if clean_input in EXIT_COMMANDS:
            print("ByteBot: Goodbye! 👋")
            break

        if clean_input == "":
            print("ByteBot: Say something!")
            continue

        reply = get_response(clean_input)
        print(f"ByteBot: {reply}")


if __name__ == "__main__":
    main()