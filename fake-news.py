#--- import the randon mudele ---
import random

#--- create subjects list ---
subjects = [
    "Sharhrukh Khan",
    "Virat Kohli",
    "Avneet Kaur",
    "A Mumbai Cat",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi",
]

#--- create actions list ---
actions = [
    "Launches",
    "Cancels",
    "Dance with",
    "Eats",
    "Declares war on",
    "Orders",
    "Celebrates",
]

#--- create place or things list ---
places_or_things = [
    "at Red Fort",
    "in Mumbai Local Train",
    "a Plate of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate",
]

#--- start the headline generation loop ---
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS🗞️  : {subject} {action} {places_or_thing}"
    print("\n"+ headline)

    user_input = input("\nDo You Want Another Headline...? (YES/NO)".strip().lower())
    if user_input == "no":
        break

#--- print goodbye message
print("\nThanks for using the Fake News Headline Generator. Have an Fun Day 😄")
