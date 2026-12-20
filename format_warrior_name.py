def warrior_name(first_name, last_name):
    """Return a Z-fighter's full name, neatly formatted"""

    full_name = f"{first_name} {last_name}"

    return full_name.title()


warrior = warrior_name('prince', 'vegita')

print(f"Registered Z-Fighter: {warrior}")

