class Restaurant:
    """Blueprint for a restaurant"""
    def __init__(self, restaurant_name, cusine_type):
        """Takes the name and cusine type of the restaurant"""
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type

    def describe_restaurant(self):
        """Prints the Restaurant name and Cusine Type"""
        print(f"\nRestaurant Name: {self.restaurant_name.title()} |"
              f" Cusine Type: {self.cusine_type.title()}"      
        )

kame_dinner = Restaurant('kame dinner', 'japanese cusine')
capsule_cafe = Restaurant('capsule cafe', 'japanese western')
buu_bakery = Restaurant('buu bakery', 'western cusine')

kame_dinner.describe_restaurant()
capsule_cafe.describe_restaurant()
buu_bakery.describe_restaurant()