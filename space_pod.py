class SpacePod:
    """Blueprint for Capsule Corp Spacepod"""
    def __init__(self, make, model, year):
        """Takes the make model and year of the Spacepod"""
        self.make = make
        self.model = model
        self.year = year

    def pod_decription(self):
        """Returns a cleanly formatted make model and year of the Spacepod"""
        full_description = f"{self.year} {self.make} {self.model}"
        return full_description.title()


goku_pod = SpacePod(
    'capsule corp',
    'attack pod mark 3',
    780
)

print(f"{goku_pod.pod_decription()}")