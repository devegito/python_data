def gravity_training(warrior_name, gravity=100):
    
    """Simulate a Z-Fighter training session in the Gravity Chamber."""

    print(f"{warrior_name.title()} steps into the Gravity Chamber.")
    print(f"Gravity level ser to {gravity}x Earth's gravity!")

gravity_training('goku')

gravity_training('vegeta', 500)

gravity_training('yamcha', 50)