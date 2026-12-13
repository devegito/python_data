prompt = "\nEnter your pizza topping."
prompt += "\nType 'quit' to Stop: "

toppings = input(prompt)

while True:
    toppings = input(prompt)
    if toppings == 'quit':
        break
    else:
        print(f"I'll add {toppings.title()} to the pizza!")
print("Thanks for adding the toppings, you pizza will be ready in 10 mins!\nThank you!")