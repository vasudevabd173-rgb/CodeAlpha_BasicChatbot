
import random
from datetime import datetime


def chatbot():

    print("================================")
    print("       PYTHON CHATBOT")
    print("================================")

    print("Chatbot: Hello! Welcome to my chatbot.")
    print("Chatbot: How can I help you?")
    print("Chatbot: Type 'bye' to exit.")

    while True:

        user_input = input("\nYou: ").lower().strip()

        if user_input in ["hi", "hello", "hey"]:
            
            responses = [
                "Hello! Nice to meet you.",
                "Hi there! How can I help you?",
                "Hey! What's going on?",
                "Hello! Hope you are having a great day!"
            ]

            print("Chatbot:", random.choice(responses))


        elif user_input == "how are you":

            responses = [
                "I'm fine, thanks! How about you?",
                "Doing great! Thanks for asking.",
                "I'm just a program, but I'm feeling fantastic!"
            ]

            print("Chatbot:", random.choice(responses))

        elif user_input == "what is your name":

            print("Chatbot: I'm Python Bot!")

        elif user_input in ["time", "what is the time", "current time"]:

            current_time = datetime.now().strftime("%I:%M:%S %p")
            print("Chatbot: Current time is", current_time)

        elif user_input in ["date", "what is the date", "today's date"]:

            current_date = datetime.now().strftime("%d-%m-%Y")
            print("Chatbot: Today's date is", current_date)


        elif user_input == "thank you":

            print("Chatbot: You're welcome!")

        elif user_input == "bye":

            print("Chatbot: Goodbye! Have a nice day!")
            break

        # Unknown messages
        else:

            print("Chatbot: Sorry, I don't understand that.")


chatbot()