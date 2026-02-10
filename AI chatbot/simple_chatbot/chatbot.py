
print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello"]:
        print("🤖 Chatbot: Hello! How can I help you?")

    elif "name" in user_input:
        print("🤖 Chatbot: I am a simple chatbot.")

    elif "how are you" in user_input:
        print("🤖 Chatbot: I'm doing great 😊")

    elif user_input == "bye":
        print("🤖 Chatbot: Goodbye!")
        break

    else:
        print("🤖 Chatbot: Sorry, I didn't understand that.")
