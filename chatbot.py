# Basic Rule-Based Chatbot

# Step 1: Define chatbot function
def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    # Step 2: Predefined responses
    if user_input == "hello" or user_input == "hi":
        return "Hi! How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "what is python":
        return "Python is a popular programming language."

    elif user_input == "what is ai":
        return "AI stands for Artificial Intelligence."

    elif user_input == "who created python":
        return "Python was created by Guido van Rossum."

    elif user_input == "thank you":
        return "You're welcome!"

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that."


# Step 3: Main chatbot program
def start_chatbot():

    print("=" * 40)
    print("       WELCOME TO PYTHON CHATBOT")
    print("=" * 40)

    print("Type 'bye' to exit the chatbot.")

    while True:

        user_input = input("\nYou: ")

        response = chatbot_response(user_input)

        print("Bot:", response)

        if user_input.lower().strip() == "bye":
            break


# Step 4: Run chatbot
start_chatbot()