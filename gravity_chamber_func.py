def set_gravity_level(fighter, *multipliers):
    print(f"\nCapsule Corp is intializing Gravity Training for {fighter.title()}!")
    for gravity in multipliers:
        print(f"\n{fighter.title()} is setting gravity to {gravity}x!")