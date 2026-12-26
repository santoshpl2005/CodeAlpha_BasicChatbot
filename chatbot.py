"""A simple rule-based chatbot for the CodeAlpha internship."""


WELCOME_MESSAGE = (
    "Hi! I'm a simple chatbot. Try saying hello, asking how I am, "
    "asking my name, or asking what I can do. Type 'bye' or 'exit' to finish."
)

RESPONSES = {
    "hello": "Hi! Welcome to my chatbot.",
    "hi": "Hi! Welcome to my chatbot.",
    "how are you": "I'm fine, thanks! How can I help you?",
    "what is your name": (
        "I'm a Python chatbot created for the CodeAlpha internship."
    ),
    "what can you do": "I can respond to simple predefined messages.",
}

GOODBYE_MESSAGE = "Goodbye! Have a nice day."
DEFAULT_RESPONSE = (
    "I don't understand that message yet. Try saying hello, how are you, "
    "what is your name, or what can you do."
)


def is_exit_message(message):
    """Return True when the user asks to end the conversation."""
    return message.strip().lower() in ("bye", "exit")


def get_response(message):
    """Return a predefined reply for a message, ignoring case and extra spaces."""
    normalized_message = message.strip().lower()
    if is_exit_message(normalized_message):
        return GOODBYE_MESSAGE
    return RESPONSES.get(normalized_message, DEFAULT_RESPONSE)


def run_chatbot():
    """Keep the terminal conversation running until the user exits."""
    print("Welcome to the CodeAlpha Basic Chatbot!")
    print(WELCOME_MESSAGE)

    while True:
        try:
            user_message = input("You: ")
        except EOFError:
            print("\nInput ended. Goodbye!")
            break

        print(f"Bot: {get_response(user_message)}")
        if is_exit_message(user_message):
            break


def main():
    """Start the command-line chatbot."""
    run_chatbot()


if __name__ == "__main__":
    main()
