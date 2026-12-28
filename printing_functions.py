def print_models(unprinted_designs, completed_models):
    while unprinted_designs:
        printing = unprinted_designs.pop()
        print(f"\n Printing 3D Capsule Model: {printing.title()}")
        completed_models.append(printing)


def show_completed_models(completed_models):
    print("\n--- COMPLETED MODELS ---")
    for model in completed_models:
        print(f"\n- {model.title()}")