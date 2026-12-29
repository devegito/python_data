class Saiyan:
    """A simple attempt to model a Saiyan Warrior"""

    def __init__(self, name, power_level):
        """Initialize name and power_level attributes."""
        self.name = name
        self.power_level = power_level

    def describe_fighter(self):
        """Printing the summary of a new Saiyan Warrior"""
        print(f"\nFighter: {self.name.title()} | Power Level: {self.power_level}")

    def power_up(self):
        """Printing The Saiyan Warrior is powering up."""
        print(f"\n{self.name.title()} is powering up! Ki is surging!")



goku = Saiyan('goku', 9001)

vegeta = Saiyan('vegeta', 18000)

goku.describe_fighter()
goku.power_up()

vegeta.describe_fighter()
vegeta.power_up()
