def train_fighters(waiting_list, completed_training):
    while waiting_list:
        current_fighter = waiting_list.pop()
        print(f"\n{current_fighter.title()} has completed the 100x Gravity Training!")
        completed_training.append(current_fighter)

def show_trained_fighters(completed_list):
    print("\n--- Gravity Chamber Training Summary ---")
    for fighter in completed_list:
        print(f"- {fighter.title()}")

waiting_fighters = [
    'goku',
    'vegeta',
    'broly'
]

trained_fighters = []

train_fighters(waiting_fighters[:], trained_fighters)
show_trained_fighters(trained_fighters)

print(f"\nOriginal waiting list: {waiting_fighters}")