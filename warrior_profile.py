def warrior_profile(first_name, last_name, power_level=''):
    """Return a dictionary of information ablout a Z-Fighter."""

    warrior = {'first': first_name.title(), 'last': last_name.title()}

    if power_level:
        warrior['power_level'] = power_level

    return warrior

warrior1 = warrior_profile('son', 'goku')

warrior2 = warrior_profile('prince', 'vegeta', power_level=9000)

print(warrior1)

print(warrior2)