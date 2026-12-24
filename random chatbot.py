import random 
destination ={
    "beaches":["bali","ushlanga rocks","maldives"],
    "mountains":["everest","deomali","pokhara"],
    "cities":["mumbai","jaipur","dubai"]
}
jokes=["Why does computer go to a doctor? Because it has virus"," He took home the prize simply because he was out standing in his field?  The Award-Winning Scarecrow."," Avoid whispering secrets in a cornfield—there are far too many ears?  Secretive Corn."]


def recommend():
    pre= input("enter beacehs,mountains or cities")
    if(pre in destination):
        place = random.choice(destination[pre])
        print("try this",place)
    else:
        print("invalid choice...try to make a choice from the options")


def packing():
    days = input("input the no days")
    place=input("enter the place")
    print(f"enjoy the holidays at {place} for these {days}!")


def chat():
    while True:
        msg = input("enter from recommend,packing or joke")
        if "recommend"in msg:
            recommend()
        elif "joke" in msg:
            print(random.choice(jokes))
        elif "packing" in msg:
            packing()
        elif msg in ["exit","bye"]:
            print ("""Good bye : ('')""")
            break
        else:
            print("enter from recommend, packing or joke")

chat()
        
           
           
