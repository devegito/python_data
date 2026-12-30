class FlyingNimbus:
    def __init__(self, name, purity_required):
        """Adds name and purity level for the new Nimbus Cloud"""
        self.name = name
        self.purity_required = purity_required

    def call_cloud(self):
        """Printing to call the Nimbus"""
        print(f"\nWarrior calls the {self.name.title()} cloud!")
        print(f"\nThe {self.name.title()} descends from the sky to answer the warrior's call")

    def purity(self):
        """Printing the Purity required to fly the Nimbus"""
        print(f"\nThe purity required to fly {self.name.title()} is {self.purity_required}!")

    def fly(self):
        """Printing the flight taken by the Nimbus Cloud"""
        print(f"\n{self.name.title()} is soaring through the clouds in top speed!")

flying_nimbus = FlyingNimbus('flying nimbus', 100)

super_nimbus = FlyingNimbus('super nimbus', 1000)

flying_nimbus.call_cloud()

flying_nimbus.purity()

flying_nimbus.fly()

super_nimbus.call_cloud()

super_nimbus.purity()

super_nimbus.fly()