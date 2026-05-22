def chatbot_response(user_input):
    user_input = user_input.lower()
    # greetings
    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello! How can I assist you today?"

    # asking about chatbot
    elif "your name" in user_input:
        return "I am your AI chatbot."

    elif "who are you" in user_input:
        return "I'm a rule-based chatbot created to assist you."

    # asking about wellbeing
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    # help
    elif "help" in user_input:
        return "You can ask me about greetings, my name, time, or general questions."

    # time (basic)
    elif "time" in user_input:
        return "I can't access real-time clock yet, but you can check your system time!"

    # simple knowledge
    elif "python" in user_input:
        return "Python is a popular programming language used for AI, web, and more."

    elif "ai" in user_input:
        return "AI stands for Artificial Intelligence, which enables machines to think and learn."

    # thanks
    elif "thank you" in user_input:
        return "You're welcome!"

    # exit
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day!"
    
    elif "add" in user_input:
        return "Try using a calculator 😄"

    # fallback
    else:
        return "Sorry, I didn't understand that. Try asking something else."


# main loop
print("Chatbot: Hello! I'm your chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("Chatbot:", response)

    if "bye" in user_input.lower() or "exit" in user_input.lower():
        break