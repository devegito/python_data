def warrior_name(first_name, last_name, middle_name=''):
    """Return a Z-Fighter's full name, nealty formatted with an optional middle name."""

    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"

    else:
        full_name = f"{first_name} {last_name}"

    return full_name.title()


warrior1 = warrior_name("son", "goku")

print(f"Registered Z-Fighter: {warrior1}")

warrior2 = warrior_name('usman', 'awan', 'malik')

print(f"Registered Z-Fighter: {warrior2}")