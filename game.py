import random

events = [
    {
        "desc": "You are tired and you see the Lotus Hotel",
        "options": ["go in", "don't go in"],
        "points": [-10, 10]
    },
    {
        "desc": "You get to choose a weapon",
        "options": ["Riptide", "Knife","Sword"],
        "points": [10,-2, 4]
    },
    {
        "desc": "You meet Arachne",
        "options": ["Fight her directly", "Tell her she's worse than Athena", "Praise her strategically"],
        "points": [-10,-20, 10]
    },
    {
        "desc": "You fell into Tauturus and are hungry",
        "options": ["Drink from the River that wipes out memories", "Starve", "Call for Bob"],
        "points": [4,-10, 10]
    }
]

print("Welcome to the Percy Jackson game!") 
name = input("What's your name halfblood?")
print(f"Welcome " + name + "!")

total_score = 0
play_again = "yes"

prophecy = input("Would you like to listen to the prophecy")

if prophecy == "yes":
    print("7 half bloods must answer the call")
    print("To storm or fire, the world must fall")
    print("An oath to keep with a final breath")
    print("And foes bare arms to the Doors of Death")
    print("")
    play_again = input("You have been chosen to go on this mission. Do you accept?")
else:
    print("Okay never mind, you probably know the prophecy by heart anyways!")
    play_again = input("You have been chosen to go on this mission. Do you accept?")

while play_again == "yes":
    print("Awesome! Let's embark on the Argo II and start a new adventure!")
    random.shuffle(events)
    for event in events:
        print(event["desc"])
        for i, options in enumerate(event["options"], start = 1):
            print(f"{i}. {options}")
        options_num = int(input("What do you do? (enter the number)"))
        if 1 <= options_num <= len(event["options"]):
            points = event["points"][options_num - 1]
            if points < 1:
                print(f" You have {points} points. That's not the best, but it's okay! You'll do better next round!")
            elif points < 5:
                print(f"You have {points} points. That's not too bad, good job!")
            else:
                print(f"Wow! Look at how many points you have, you have {points} Anpoints. That's awesome, real halfblood over here!")
            total_score += points
    print(f"Your total score this round is: {total_score}. Great job!")
    play_again = input("Uh oh, I'm afraid there are more challenges up ahead. Would you like to continue after a break on the Argo II or would you like to quit? (yes/no)")
