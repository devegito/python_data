prompt = "\nEnter the Dragon Ball location you found,"
prompt += "\nEnter 'quit' to turn off the dragon radar: "

location = ""

while location != 'quit':
    location = input(prompt)
    if location != 'quit':
        print(f"Dragon Radar locked onto: {location}")