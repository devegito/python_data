class Restaurant:
    """Blueprint for a restaurant"""
    def __init__(self, restaurant_name, cuisine_type, number_served=0):
        """Takes the name and cuisine type of the restaurant with the number of customers served"""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = number_served

    def describe_restaurant(self):
        """Prints the Restaurant name and Cuisine Type"""
        print(f"\nRestaurant Name: {self.restaurant_name.title()} |"
              f" Cuisine Type: {self.cuisine_type.title()}"      
        )

    def open_restaurant(self):
        """Prints that the restaurant is open"""
        print(f"\nThe {self.restaurant_name.title()} Restaurant is Open!")

    def customers_served(self):
        """Prints and shows the numbers of customers served"""
        print(f"\n--- {self.restaurant_name.upper()} ---")
        print(f"\nTotal Customers served: {self.number_served}")

    def increment_customer_served(self, additional_customers):
        """Adds the new customers to the existing customer numbers"""
        if additional_customers > 0:
            self.number_served += additional_customers
            print(
                f"\nNew customers: {additional_customers}"
            )
        else:
            print(f"\nError: Customer numbers should be positive!")

    def set_number_served(self, number_served):
        if number_served >= self.number_served:
            self.number_served = number_served
        else:
            print(
                f"You cannot lower the number of customer served!"
            )

kame_dinner = Restaurant('kame dinner', 'japanese cuisine')
capsule_cafe = Restaurant('capsule cafe', 'japanese western')
buu_bakery = Restaurant('buu bakery', 'western cuisine')

kame_dinner.describe_restaurant()
kame_dinner.open_restaurant()
kame_dinner.increment_customer_served(15)
kame_dinner.customers_served()
kame_dinner.increment_customer_served(50)
kame_dinner.customers_served()
kame_dinner.increment_customer_served(25)
kame_dinner.customers_served()
kame_dinner.set_number_served(10)