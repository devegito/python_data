class DragonRadar:
    """Blueprint for a Dragon Radar"""

    def __init__(self, model, scanning_distance):
        """Takes specs for the Dragon Radar"""
        self.model = model
        self.scanning_distance = scanning_distance

    def radar(self):
        """Prints model name and scanning radius of the Radar"""
        print("--- DRAGON RADAR SPECS ---")
        print(f"Model: {self.model.title()} | Scanning Radius: {self.scanning_distance}km")

mark_ii = DragonRadar('mark 2', 500)

mark_ii.radar()