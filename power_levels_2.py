data = {}

active = True

while active:
    name = input("What's your Name, Warrior?: ")
    power_level = int(input("What's your Power Level?: "))

    data[name] = power_level

    repeat = input("Would another Warrior like to repond? (y/n): ")
    if repeat == 'n':
        active = False

print("\n--- Poll Result ---")
for name, power_level in data.items():
    print(f"{name} has the Power Level of {power_level}!")
