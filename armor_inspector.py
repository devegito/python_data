class SaiyanArmor:
    """Takes the Armour Model and Defence Level of the Armor"""
    def __init__(self, model, defence_lvl):
        self.model = model
        self.defence_lvl = defence_lvl

vegeta_armor = SaiyanArmor('armor v1', 1)

print("--- Armour Specs ---")
print(f"\nArmor Model: {vegeta_armor.model.title()} | Defence Level: Level {vegeta_armor.defence_lvl}")

