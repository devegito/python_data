training_polls = {}

polling_active = True

while polling_active:
    name = input("What's your name?: ")
    location = input("What's your dream training location?: ")
    training_polls[name] = location
    repeat = input("Would another warrior like to log their name and training location? (y/n): ")
    if repeat == "n":
        polling_active = False

for name, location in training_polls.items():
    print(f"{name.capitalize()} wants to train at {location.capitalize()}!")