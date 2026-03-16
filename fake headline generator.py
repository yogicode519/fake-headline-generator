import random as rd

subjects = [
    "Shahrukh khan",
    "Virat kohli",
    "Prime minister Modi Ji",
    "A monkey group in Uttarakhand",
    "An aunty from a colony of Bihar",
    "Nirmala sitharaman",
]

actions = [
    "declares",
    "eats",
    "stole",
    "rides",
    "dances with",
]

place_or_things = [
    "at red fort",
    "Bihar",
    "at ganga ghat",
    "inside parliament",
    "during ipl match",
    "a packet of chips",
]

while True:
    subject = rd.choice(subjects)
    action = rd.choice(actions)
    place_or_thing = rd.choice(place_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (Yes/No): ").strip().lower()
    if user_input == "no":
        print("Thanks for using headline generator. Have a fun day. Goodbye!")
        break