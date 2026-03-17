# Simple AI Chatbot using if-else logic

import datetime
import random

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day!"
    elif "thank" in user_input:
        return "You're welcome!"
    elif "help" in user_input or "support" in user_input:
        return "Sure, I'm here to help. What do you need?"
    elif "your name" in user_input:
        return "I’m your friendly chatbot "
    elif "time" in user_input:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}"
    elif "date" in user_input:
        today = datetime.date.today().strftime("%d-%m-%Y")
        return f"Today's date is {today}"
    elif "joke" in user_input:
        jokes = [
            "Why don’t scientists trust atoms? Because they make up everything!",
            "Why did the computer go to the doctor? Because it caught a virus!",
            "I told my laptop a joke… it didn’t laugh, it just gave me a byte."
        ]
        return random.choice(jokes)
    elif "weather" in user_input:
        return "I can’t check live weather yet, but you can ask me about other things!"
    elif "who are you" in user_input:
        return "I’m a simple chatbot built in Python to chat with you."
    else:
        return "Sorry, I didn’t understand that. Can you rephrase?"

# Chat loop
print("Chatbot is ready! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Bot: Chat ended. See you soon!")
        break
    response = chatbot_response(user_input)
    print("Bot:", response)