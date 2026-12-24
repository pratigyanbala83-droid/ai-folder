print("HELLOOO! I am AI Bot. Whats your name? ")

name = input()

print(f"Nice to meet you,{name}!")


print("How are you feeling today? (good/bad):")
mood = input().lower()


if mood=="good":
    print("I am glad to hear that")
elif mood=="bad":
    print("I am so sorry to hear that....hope things would get better soon....")
else:
    print("Hmm...i see...sometimes emotions become too hard to put them into words...")


print(f"It was nice chatting with you {name}.lets continue!")

print("What would you like to talk about?")
print("1. Science")
print("2. Technology")
print("3.Hobbies")
print("4.Jokes")
print("5.General conversation")

topic=input("Choose a topic:").lower().strip()

if topic=="science" or topic == "1":
    print("Chatbot: What hobbies do you enjoy in your free time?")
elif topic == "technology" or topic == "2":
    print("chatbot:Technology is changing the world through AI and roboics!")
elif topic == "hobbies"or topic == "3":
    print("chatbot: What hobbies do you enjoy in your free time?")
elif topic == "jokes" or topic == "4":
    print("Chatbot: Why did the computer go to the doctor")
    print("Because it had a virus!")
elif topic =="general conversation" or topic == "5":
    print("Chatbot: Thats interesting! Tell me more about your day.")
else:
    print("Chatbot: Sorry, I do not know that topic yet...but I would still love to hear more about that topic from you!")
    
    
    
    
repeat = input("\nWould you like to continue chatting? (yes/no): ")
repeat = repeat.lower().strip()

if repeat == "no":
        print("\nChatbot: Goodbye,", name, "!")
        print("It was nice talking to you!")
         

elif repeat == "yes":
        print("\nChatbot: Great! Let's continue!")

else:
        print("Chatbot: I'll start another conversation!")

print("it was splendid talking wih you..... i will wait eagerrly for our next talk thank you")