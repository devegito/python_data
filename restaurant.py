class Restaurant:
    """Blueprint for a restaurant"""
    def __init__(self, restaurant_name, cusine_type):
        """Takes the name and cusine type of the restaurant"""
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type

    def describe_restaurant(self):
        """Prints Restaurant name and Cusine type"""
        print(f"\nRestaurant Name: The {self.restaurant_name.title()} Restaurant | Cusine Type: " 
              f"{self.cusine_type.title()}"
              
        )

    def open_restaurant(self):
        print(
            f"\nThe {self.restaurant_name.title()} Restaurant is now Open!"
        )

new_restaurant = Restaurant('Kame Dinner', 'Japanese Cusine')

new_restaurant.describe_restaurant()
new_restaurant.open_restaurant()