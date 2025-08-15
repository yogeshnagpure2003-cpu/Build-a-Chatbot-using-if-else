# rule_based_chatbot.py

def chatbot_response(user_input):
    # Lowercase for easier matching
    user_input = user_input.lower()

    # Rule-based responses
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a program, but I'm running smoothly!"
    elif "your name" in user_input:
        return "I'm ChatBot 1.0, your friendly assistant."
    elif "bye" in user_input:
        return "Goodbye! Have a great day."
    elif "help" in user_input:
        return "I can respond to greetings, questions about my name, or 'how are you'."
    else:
        return "Sorry, I didn't understand that. Try asking for 'help'."

def main():
    print("ChatBot 1.0: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"ChatBot: {response}")
        if "bye" in user_input.lower():
            break

if __name__ == "__main__":
    main()
