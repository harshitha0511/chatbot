import random
import time
from datetime import datetime, date

# -----------------------------
# Human Typing Effect
# -----------------------------
def bot_reply(text):
    print("Bot: ", end="")
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

print("=" * 45)
print("🤖 AI CHATBOT")
print("Type 'bye' to exit.")
print("=" * 45)

user_name = ""

greetings = [
    "Hello! 😊",
    "Hi! Nice to see you.",
    "Hey! How's your day going?",
    "Hello there!"
]

how_are_you = [
    "I'm doing great! Thanks for asking.",
    "I'm fine. What about you?",
    "Everything is running perfectly!"
]

jokes = [
    "Why do programmers prefer Python? Because it's simple and powerful!",
    "I told my computer a joke... now it won't stop laughing!",
    "Debugging is like being a detective in a crime movie where you are also the criminal."
]

facts = [
    "Honey never spoils.",
    "Python was created by Guido van Rossum.",
    "The human brain has around 86 billion neurons.",
    "Octopuses have three hearts."
]

quotes = [
    "Success comes from consistency.",
    "Believe in yourself.",
    "Small progress every day adds up.",
    "Never stop learning."
]

while True:

    user = input("\nYou: ").lower().strip()

    # Exit
    if user == "bye":
        bot_reply("Goodbye! Have a wonderful day. 👋")
        break

    # Greetings
    elif user in ["hi", "hello", "hey", "good morning", "good evening"]:
        bot_reply(random.choice(greetings))

    # Name
    elif "my name is" in user:
        user_name = user.replace("my name is", "").strip().title()
        bot_reply(f"Nice to meet you, {user_name}! 😊")

    elif "what is my name" in user:
        if user_name:
            bot_reply(f"Your name is {user_name}.")
        else:
            bot_reply("You haven't told me your name yet.")

    # How are you
    elif "how are you" in user:
        bot_reply(random.choice(how_are_you))

    # Time
    elif "time" in user:
        bot_reply("Current time is " +
                  datetime.now().strftime("%I:%M:%S %p"))

    # Date
    elif "date" in user:
        bot_reply("Today's date is " + str(date.today()))

    # Creator
    elif "who created you" in user:
        bot_reply("I was created using Python programmer!")

    # Help
    elif "help" in user:
        bot_reply("""You can ask me about:
- Time
- Date
- Tell jokes
- Fun facts
- Motivation
- Study tips
- Math
- Your name
- Greetings
- And more!""")

    # Feeling
    elif "good" in user or "fine" in user:
        bot_reply("That's wonderful to hear! 😊")

    elif "sad" in user:
        bot_reply("I'm sorry you're feeling sad. Remember, every difficult day passes. ❤️")

    # Study
    elif "study" in user:
        bot_reply("Study a little every day. Consistency beats cramming!")

    # Favorite color
    elif "favorite color" in user or "favourite color" in user:
        bot_reply("I like blue because it reminds me of the sky.")

    # Joke
    elif "joke" in user:
        bot_reply(random.choice(jokes))

    # Motivation
    elif "motivate" in user or "motivation" in user:
        bot_reply(random.choice(quotes))

    # Fun Fact
    elif "fact" in user:
        bot_reply(random.choice(facts))


    # Math
    elif user.startswith("calculate"):
        try:
            expression = user.replace("calculate", "")
            answer = eval(expression)
            bot_reply(f"The answer is {answer}")
        except:
            bot_reply("Please enter a valid mathematical expression.")

    # Thanks
    elif "thank" in user:
        bot_reply("You're welcome! 😊")

    
    # Default
    else:
        replies = [
            "That's interesting! Tell me more.",
            "Can you explain that differently?",
            "I'm still learning. 😊",
            "I don't fully understand yet.",
            "That's something I'll learn in the future!"
        ]
        bot_reply(random.choice(replies))