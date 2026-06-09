# chatbot.py

def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hey! How can I help you today?"

    elif any(word in text for word in ["bye", "goodbye", "quit"]):
        return "Goodbye! Have a great day."

    elif "help" in text:
        return "Sure! You can ask me about: greetings, the weather, or jokes."

    elif "weather" in text:
        return "I don't have live data yet, but it's always sunny in Python land! ☀️"

    elif "joke" in text:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    else:
        return "Hmm, I didn't quite get that. Try asking about the weather or a joke!"


def main():
    print("Chatbot ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if not user_input.strip():
            continue
        response = get_response(user_input)
        print(f"Bot: {response}\n")
        if any(word in user_input.lower() for word in ["bye", "goodbye", "quit"]):
            break


if __name__ == "__main__":
    main()