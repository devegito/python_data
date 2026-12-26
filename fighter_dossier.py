def build_fighter_dossier(
        first_name,
        last_name,
        **fighter_info
):
    profile = {
        'first_name' : first_name.title(),
        'last_name' : last_name.title(),
        **fighter_info
    }
    return(profile)


Goku = build_fighter_dossier(
    'son',
    'goku',
    form = 'Super Saiyan God',
    technique = 'Kamehameha'
)

Vegeta = build_fighter_dossier(
    'prince',
    'vegeta',
    power_level = '9000',
    rival = 'goku',
    home_planet = 'planet vegeta'
)

print("--- Goku's Profile ---")
print(f"{Goku}")

print("--- Vegeta's Profile ---")
print(f"{Vegeta}")
