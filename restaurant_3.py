class Restaurant:
    """Blueprint for a restaurant"""
    def __init__(self, restaurant_name, cusine_type, number_served=0):
        """Takes the name and cusine type of the restaurant with the number of customers served"""
        self.restaurant_name = restaurant_name
        self.cusine_type = cusine_type
        self.number_served = number_served

    def describe_restaurant(self):
        """Prints the Restaurant name and Cusine Type"""
        print(f"\nRestaurant Name: {self.restaurant_name.title()} |"
              f" Cusine Type: {self.cusine_type.title()}"      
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


kame_dinner = Restaurant('kame dinner', 'japanese cusine')
capsule_cafe = Restaurant('capsule cafe', 'japanese western')
buu_bakery = Restaurant('buu bakery', 'western cusine')

kame_dinner.describe_restaurant()
kame_dinner.open_restaurant()
kame_dinner.increment_customer_served(5)
kame_dinner.customers_served()
kame_dinner.increment_customer_served(6)
kame_dinner.customers_served()
kame_dinner.increment_customer_served(-2)