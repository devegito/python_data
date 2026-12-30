class SaiyanBattleArmour:
    def __init__(self, name, defence_rating):
        """This method takes the Warrior's name and Defencee Rating of the Armor"""
        self.name = name
        self.defence_rating = defence_rating


    def summary(self):
        """Prints Warrior's name and Armor Defence Rating"""
        print(f"\nWarrior Name: {self.name.title()} | Armor Defence Level: {self.defence_rating}")

    def repair_armour(self):
        """Prints the repairing of the Battle Armor"""
        print(f"\nCapsule Corp Nanobots are actively repairing the armor of {self.name.title()} to repair it back to 10!")

vegeta_armour = SaiyanBattleArmour('vegeta', 6)

trunks_armour = SaiyanBattleArmour('trunks', 2)

vegeta_armour.summary()

vegeta_armour.repair_armour()

trunks_armour.summary()

trunks_armour.repair_armour()