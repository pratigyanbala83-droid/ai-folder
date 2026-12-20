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


print(f"It was nice chatting with you {name}.Goodbye!")