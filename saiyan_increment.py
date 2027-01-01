class Saiyan:
    """Blueprint for Increment in a Saiyan Power level"""
    def __init__(self, name, power_level=5000):
        """Takes the name and power level to add in the existing power"""
        self.name = name
        self.power_level = power_level

    def show_power(self):
        """Prints the power level of the Saiyan"""
        print(f"{self.name.title()}'s power level is {self.power_level}!")

    def train(self, power_gained):
        if power_gained > 0:
            self.power_level += power_gained
            print(f"{self.name.title()} trained and gained {power_gained}!")
            print(f"New power level is {self.power_level}!")

        else:
            print("Training power gain must be positive!")

goku = Saiyan('goku')

goku.show_power()

goku.train(1500)

goku.show_power()

goku.train(-50)

goku.show_power()