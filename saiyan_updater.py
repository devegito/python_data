class Saiyan:
    def __init__(self, name, power_level=5000):
        self.name = name
        self.power_level = power_level

    def show_power(self):
        print(f"{self.name.title()}'s power level is {self.power_level}!")

    def update_power(self, new_power):
        if new_power >= self.power_level:
            self.power_level = new_power

        else:
            print(f"{self.name.title()}'s power level cannot be decreased!")

goku = Saiyan('goku')

goku.show_power()

goku.update_power(4000)

goku.show_power()

goku.update_power(9001)

goku.show_power()