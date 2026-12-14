sandwich_orders = [
    'Tuna Sandwich',
    'Turkey Sandwich',
    'Club Sandwich'
]

finished_sandwiches = []

while sandwich_orders:
    current_sandwich = sandwich_orders.pop()

    print(f"I made your {current_sandwich}")
    
    finished_sandwiches.append(current_sandwich)

for finished_sandwich in finished_sandwiches:
    print(f"Enjoy your {finished_sandwich}")