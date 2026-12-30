class Restaurant:
    """Blueprint for a restaurant"""
    def __init__(self, restaurant_name, cusine_type):
        """Takes the name and cusine type of the restaurant"""
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type

new_restaurant = Restaurant('Kame Dinner', 'Japanese Cusine')

print(f"\nRestaurant Name: The {new_restaurant.restaurant_name.title()} Restaurant | Cusine Type: " 
      f"{new_restaurant.cusine_type.title()}"
              
)

print(
    f"\nThe {new_restaurant.restaurant_name.title()} Restaurant is now Open!"
)