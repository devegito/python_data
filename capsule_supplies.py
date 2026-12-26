def prepare_capsuledrop(*supplies):
    print(f"--- Capsule Corp is packing a {supplies} Capsule!")
    for item in supplies:
        print(f"- {item.title()}")


prepare_capsuledrop(
    'senzu bean'
)

prepare_capsuledrop(
    'senzu bean',
    'battle armour',
    'dragon radar',
    'scouter'
)