def build_profile(first, last, **user_info):
    profile = {
        'first_name' : first.title(),
        'last_name' : last.title(),
        **user_info
    }
    return(profile)
goku_dossier = build_profile(
    'son',
    'goku',
    form = 'Super Saiyan',
    rival = 'Vegita',
    home_planet = 'Earth',
    technique = 'Kamehameha'
)

print(goku_dossier)