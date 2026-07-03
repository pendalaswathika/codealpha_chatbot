print("Welcome to Python ChatBot")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").strip().lower()

    if user == "hello":
        print("Bot: Hello! How can I help you?")
    elif user == "hi":
        print("Bot: Hi! Nice to meet you.")
    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking.")
    elif user == "what is your name":
        print("Bot: My name is Python ChatBot.")
    elif user == "who created you":
        print("Bot: I was created using Python.")
    elif user == "thank you":
        print("Bot: You are welcome.")
    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I do not understand your question.")