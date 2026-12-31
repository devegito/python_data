class Saiyan:
    def __init__(self, name, power_level=5000):
        self.name = name
        self.power_level = power_level

    def show_power(self):
        print(f"{self.name.title()}'s power level is {self.power_level}!")

goku = Saiyan('goku')

goku.show_power()
goku.power_level = 9001
goku.show_power()