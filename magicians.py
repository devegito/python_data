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

show_magicians(magician_names)