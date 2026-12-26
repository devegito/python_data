def build_profile(first, last, **user_info):
    profile = {}
    profile = {
        'first_name' : first.title(),
        'last_name' : last.title()
    }
    profile.update(user_info)

    return(profile)


Goku = build_profile(
    'son',
    'goku',
    home = 'Mount Paozu',
    mentor = 'Master Roshi'
)

Vegeta = build_profile(
    'prince',
    'vegeta',
    home = 'Planet Vegeta',
    form = 'Super Saiyan'
)

print(f"--- Goku's profile ---\n{Goku}")

print(f"--- Vegeta's profile ---\n{Vegeta}")