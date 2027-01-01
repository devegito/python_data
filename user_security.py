class User:
    """Blueprint for Gravity Training Room User login system"""
    def __init__(self, first_name, last_name, username, email, login_attempts=0):
        """Takes the User data"""
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.login_attempts = login_attempts

    def profile_summary(self):
        """Prints the Summary of User data"""
        print(f"\n--- {self.first_name.upper()} {self.last_name.upper()}'s PROFILE ---")
        print(
            f"\n- First Name: {self.first_name.title()}"
            f"\n- Last Name: {self.last_name.title()}"
            f"\n- Username: @{self.username.lower()}"
            f"\n- Email: {self.email.lower()}@capsulecorp.com"
        )

    def greet_user(self):
        """Prints a greeting to the User"""
        print(f"Welcome back to Capsule Corp HQ {self.first_name.title()} {self.last_name.title()}!")

    def increment_login_attempts(self):
        """prints the numbers of login attempts"""
        self.login_attempts += 1
        print(
            f"\nA login attempt was made."
            f"\nLogin Attempts: {self.login_attempts}"
        )


    def reset_login_attempts(self):
        self.login_attempts = 0
        print(
            f"\nLogin attempts were reset."
        )

vegeta = User(
    'prince',
    'vegeta',
    'prince_vegeta',
    'princevegeta',

)

vegeta.greet_user()
vegeta.profile_summary()

vegeta.increment_login_attempts()
vegeta.increment_login_attempts()
vegeta.increment_login_attempts()
vegeta.increment_login_attempts()

vegeta.reset_login_attempts()

vegeta.increment_login_attempts()