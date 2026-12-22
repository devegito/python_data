def warrior_profile(first_name, last_name):
    return f"{first_name} {last_name}".title()

while True:
    print("\nPlease type your name")
    print("(type 'q' to quit.): ")

    f_name = input("First name: ")
    if f_name.lower() == 'q':
        break

    l_name = input("Last name: ")
    if l_name == 'q':
        break

    warrior = warrior_profile(f_name, l_name)

    print(f"\nWelcome to the Tournament, {warrior}")