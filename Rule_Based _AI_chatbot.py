print("=" * 50)
print("Welcome To The Rule Based AI Chatbot")
print("Type 'bye' anytime to exit.")
print("=" * 50)

while True:

    user = input("You: ").lower()

    if user == "hello" or user == "hi" or user == "hey":
        print("Bot: Hello! How are you?")

    elif user == "i am fine. what about you?":
        print("Bot: I am doing great. Thanks for asking!")

    elif user == "what is ai?":
        print("Bot: AI stands for Artificial Intelligence. It is a branch of Computer Science that enables machines to perform tasks requiring human intelligence.")

    elif user == "types of ai?":
        print("Bot: There are 3 main types of AI:")
        print("1. Narrow AI")
        print("2. General AI")
        print("3. Super AI")

    elif user == "who are you?":
        print("Bot: I am a Rule-Based AI Chatbot.")

    elif user == "what's your name?" or user == "what is your name?":
        print("Bot: My name is RuleBot.")

    elif user == "i need help":
        print("Bot: Sure! Tell me how I can help you.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I can't answer that.")