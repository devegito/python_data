def make_bento(warrior, *items):
    print(f"\n--- Master Roshi is prepairing a Bento Box for {warrior.title()} ---")
    for food in items:
        print(f"- {food.title()}")

make_bento('yamcha', 'rice ball')

make_bento(
    'krillin',
    'steamed dumplings',
    'roasted chicken',
    'green tea'
)

make_bento(
    'goku',
    'fried chicken',
    'noodle soup',
    'rice balls',
    'teriyaki beef',
    'mochi'
)