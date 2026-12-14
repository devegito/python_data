bento_orders = [
    'dino Steak',
    'poisonous mushrooms',
    'ramen',
    'poisonous mushrooms',
    'chicken drumsticks',
    'poisonous mushrooms'
]

finished_bentos = []

print("\nMaster Roshi: Yamcha! What have you done!?\nMaster Roshi: All poisonous mushrooms must be removed from the orders!")

while 'poisonous mushrooms' in bento_orders:
    bento_orders.remove('poisonous mushrooms')

while bento_orders:
    safe_bento_meal = bento_orders.pop()
    print(f"\nMaster Roshi: Now this {safe_bento_meal.title()} is safe to eat!")

    finished_bentos.append(safe_bento_meal)

print("\nClean meals served to Z-Fighters:")
for finished_bento in finished_bentos:
    print(f"\n{finished_bento.title()}")