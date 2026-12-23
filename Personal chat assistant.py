#Rule based AI python chatBot

import datetime 
import time

name= input("Welcome, enter you name : ")

presentHour= datetime.datetime.now().hour

if 5<= presentHour <= 11:
    print("Good Morning, ",name)
elif 11 <= presentHour <= 17:
    print("Good Afternoon, ", name)
elif 17<= presentHour <= 20:
    print("Good evening,", name)
else :
    print("Good night,", name)

print("Namaste! Welcome to ChatBot.")
print("You can ask me basic questions, Type 'bye' to exit.")

# ChatBot Memory creation [Dictionary of responses]

responses= {
    "hello": "Hi, Welcome. How are you?",
    "how are you": "I am very fine thank you!",
    "who are you": "I am a smart AI chatBot",
    "motivate me": "Keep going. Every bug of your project makes you a better developer",
    "i am happy": "Great to hear that!",
    "bye":"Goodbye! have a nice day."
}

#Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]

    return "Can't answer, I'm still learning!"


# Take user input 

while True:
    userInput= input("Please ask your question:")
    reply= getResponseOfBot(userInput)
    print("Bot Response :", reply)

    if "bye" in userInput.lower():
        break
    







