pizzas = [
    'meat lovers',
    'veggie supreme',
    'barbecue chicken'
]
friend_pizza = pizzas[:]

pizzas.append('super saiyan pepperoni')
friend_pizza.append('ultra instinct hawaiian')


print("\nMy favorite pizzas are:")
for pizza in pizzas:
    print(f"- {pizza.title()}")

print("\nMy friend's favorite pizza are:")
for pizza in friend_pizza:
    print(f"- {pizza.title()}")