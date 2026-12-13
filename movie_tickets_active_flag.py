prompt = "\nMention you age to get the movie ticket"
prompt += "\nType 'quit' if you want to stop: "

active = True

while active:
    age = input(prompt)

    if age == 'quit':
        active = False

    else:
        age = int(age)

        if age < 3:
            print("The ticket is free for Toddlers!")
        elif age <= 12:
            print("The price is 10$!")
        else:
            print("The price is 15$!")

print("Have a great day!\nEnjoy the movie!")