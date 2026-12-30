class Warrior:
    """Blueprint for Warrior database at Capsule Corp"""
    def __init__(self, first_name, last_name, power_level, home_planet):
        """Takes the data from the Warrior"""
        self.first_name = first_name
        self.last_name = last_name
        self.power_level = power_level
        self.home_planet = home_planet

    def warrior_profile(self):
        """Prints Warrior data"""
        print(
            f"\n--- {self.first_name.upper()} {self.last_name.upper()}'S PROFILE ---"
        )
        print(
            f"\n- First Name: {self.first_name.title()}"
            f"\n- Last Name: {self.last_name.title()}"
            f"\n- Power Level: {self.power_level}"
            f"\n- Home Planet: Planet {self.home_planet.title()}"
        )
    def greet_warrior(self):
        """Prints a greeting to the Warrior"""
        print(
            f"\nWelcome back to Capsule Corp HQ, {self.first_name.title()} {self.last_name.title()}!"
        )

goku_profile = Warrior(
    'son',
    'goku',
    '9001',
    'earth'
)

vegeta_profile = Warrior(
    'prince',
    'vegeta',
    '8500',
    'vegeta'
)

goku_profile.warrior_profile()
goku_profile.greet_warrior()

vegeta_profile.warrior_profile()
vegeta_profile.greet_warrior()