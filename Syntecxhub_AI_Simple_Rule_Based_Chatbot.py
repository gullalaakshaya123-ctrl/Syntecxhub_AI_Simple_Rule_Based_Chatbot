import datetime

# Knowledge base
knowledge_base = {
    "python": "Python is a popular programming language used for AI, web development, and more.",
    "ai": "Artificial Intelligence is the simulation of human intelligence by machines.",
    "syntecxhub": "Syntecxhub provides internship projects and practical learning opportunities."
}

# Conversation history file
history_file = "chat_history.txt"


# Save conversation
def log_conversation(user_input, bot_response):
    with open(history_file, "a") as file:
        file.write(f"User: {user_input}\n")
        file.write(f"Bot: {bot_response}\n")
        file.write(f"Time: {datetime.datetime.now()}\n\n")


# Rule-based chatbot responses
def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How can I assist you today?"

    # Help
    elif "help" in user_input:
        return "I can answer questions about Python, AI, Syntecxhub, or just chat with you."

    # Small talk
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! Thanks for asking."

    # Exit
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day."

    # Knowledge base questions
    else:
        for key in knowledge_base:
            if key in user_input:
                return knowledge_base[key]

    # Default response
    return "Sorry, I don't understand that. Can you rephrase?"


# Main chatbot loop
def main():
    print("=== Welcome to Simple Rule-Based Chatbot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")

        response = chatbot_response(user_input)

        print("Bot:", response)

        # Save conversation
        log_conversation(user_input, response)

        # Exit condition
        if user_input.lower() in ["bye", "exit", "quit"]:
            break


# Run chatbot
if __name__ == "__main__":
    main()