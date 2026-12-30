class Namekian:
    """Blueprint to create a new Namekian Warrior."""
    def __init__(self, name, ki_level):
        """Adds name and Ki levels for the new Namekian Warriors"""
        self.name = name
        self.ki_level = ki_level

    def describe_warrior(self):
        """Prints the names and Ki level of the Namekian Warriors"""
        print(f"\nNamekian Warrior: {self.name.title()} | Ki Level: {self.ki_level}")

    def regenerate(self):
        """Prints the Regenerating Ability of the Namekian Warrior"""
        print(f"\n{self.name.title()} is concentrating Ki! Damaged limbs are regenerating!")

piccolo = Namekian('piccolo', 8000)

nail = Namekian('nail', 4200)

piccolo.describe_warrior()

piccolo.regenerate()

nail.describe_warrior()

nail.regenerate()