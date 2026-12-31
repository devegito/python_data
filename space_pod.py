class SpacePod:
    """Blueprint for Capsule Corp Spacepod"""
    def __init__(self, make, model, year, fuel_level=100):
        """Takes the make model and year of the Spacepod"""
        self.make = make
        self.model = model
        self.year = year
        self.fuel_level = fuel_level

    def pod_decription(self):
        """Returns a cleanly formatted make model and year of the Spacepod"""
        full_description = f"{self.year} {self.make} {self.model}"
        return full_description.title()

    def travel(self, distance):
        fuel_required = distance * 10
        if self.fuel_level >= fuel_required:
            self.fuel_level -= fuel_required
            print(f"Traveled {distance} lightyears. Remaining fuel: {self.fuel_level}")
        else:
            print(f"Not enough fuel to travel {distance} lightyears! Current fuel: {self.fuel_level}")


goku_pod = SpacePod(
    'capsule corp',
    'attack pod mark 3',
    780
)

print(f"{goku_pod.pod_decription()}")

goku_pod.travel(2)
goku_pod.travel(5)
goku_pod.travel(10)