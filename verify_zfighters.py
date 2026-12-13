unconfirmed_zfighters = [
    'yamcha',
    'tien',
    'piccolo'
]

confirmed_zfighters = []

while unconfirmed_zfighters:
    current_fighter = unconfirmed_zfighters.pop()

    print(f"Verifying fighter: {current_fighter.title()}")
    confirmed_zfighters.append(current_fighter)

print("\nThe following fighters have been confirmed: ")
for confirmed_fighter in confirmed_zfighters:
    
    print(confirmed_fighter.title())