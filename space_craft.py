class SpaceCraft:
    def __init__(self, name, model, flight_hours=0):
        self.name = name
        self.model = model
        self.flight_hours = flight_hours

    def get_info(self):
        spacecraft_profile = f"{self.name} {self.model} {self.flight_hours}"
        return spacecraft_profile.title()

    def update_flight_hours(self, hours):
        if hours >= self.flight_hours:
            self.flight_hours = hours
        else:
            print("Error: Cannot decrease logged flight hours!")

    def add_flight_hours(self, hours):
        self.flight_hours += hours

space_pod = SpaceCraft('Gravity Cruiser', 'MK=IV')

space_pod.add_flight_hours(15)

space_pod.update_flight_hours(50)

space_pod.update_flight_hours(10)

space_pod.get_info()