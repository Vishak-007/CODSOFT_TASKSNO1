
from datetime import datetime


def get_response(user_input):
    text = user_input.lower().strip()

    if text in ["hi", "hello", "hey", "hii"]:
        return "Hello! How can I help you?"
    elif "how are you" in text:
        return "I am just a bot, but I am doing fine. What about you?"
    elif "your name" in text:
        return "My name is ChatBot. I was made for the CODSOFT internship."
    elif "time" in text:
        return "The current time is " + datetime.now().strftime("%H:%M")
    elif "date" in text:
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y")
    elif "help" in text:
        return "You can ask me my name, the time, the date, or just say hi."
    elif "thank" in text:
        return "You're welcome!"
    elif "fine" in text or "good" in text:
        return "Nice to hear that!"
    elif text in ["bye", "exit", "quit"]:
        return "Bye! Have a nice day."
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."


print("ChatBot: Hi! I am a simple chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ")
    reply = get_response(user)
    print("ChatBot:", reply)
    if user.lower().strip() in ["bye", "exit", "quit"]:
        break
