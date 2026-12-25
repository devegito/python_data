def make_great(magician_list):
    great_magicians = []
    while magician_list:
        spell = f"{magician_list.pop()} the Great"
        great_magicians.append(spell.title())
        
    for magician in great_magicians:
        magician_list.append(magician)
        


def show_magicians(magician_list):
    print("\n--- MAGICIAN LIST ---")
    for magician in magician_list:
        print(f"\n- Master Sorcerer: {magician.title()}")


magician_names = [
    'fortuneteller baba',
    'babidi',
    'bibidi',
    'moro'
]

make_great(magician_names)
show_magicians(magician_names)