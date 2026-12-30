class BattleMech:
    """This is blueprint of Capsule Corp's Battle Mech"""
    def __init__(self, model, user_name):
        self.model = model
        self.user_name = user_name

    def launch_into_battle(self):
        """Prints the launching of the Mech Model for Battle"""
        print(f"\nUser {self.user_name.title()} is launching {self.model.title()} in to combat!")

    def deploy_shield(self):
        """Prints the deploying shield to protect the user"""
        print(f"\n{self.model.title()} has deployed shield to protect {self.user_name.title()}!")

trunks_mech = BattleMech('mark 5', 'trunks')

trunks_mech.launch_into_battle()
trunks_mech.deploy_shield()