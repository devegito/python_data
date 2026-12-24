def collect_dragonballs(missing_list, collected_list):
    while missing_list:
        found_ball = missing_list.pop()
        print(f"\nBulma found the {found_ball}!")
        collected_list.append(found_ball)

def show_radar_inventory(collected_list):
    print("\n--- FOUND DRAGON BALLS ---")
    for balls in collected_list:
        print(f"- {balls}")

missing_dragonballs = [
    '1-Star Ball',
    '2-Star Ball',
    '3-Star Ball',
    '4-Star Ball',
    '5-Star Ball',
    '6-Star Ball',
    '7-Star Ball'
]

collected_dragonballs = []

missing_dragonballs.reverse()

collect_dragonballs(missing_dragonballs, collected_dragonballs)

show_radar_inventory(collected_dragonballs)

print(f"\n--- MISSING DRAGON BALLS ---")
print(f"{missing_dragonballs}")