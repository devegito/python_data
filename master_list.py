def deploy_items(available_items, deployed_items):
    while available_items:
        chosen_item = available_items.pop()
        print(f"\nBulma has successfully deployed {chosen_item.title()} into the field!")
        deployed_items.append(chosen_item.title())


def show_deployed_report(deployed_items):
    print(f"\n--- ACTIVE EQUIPMENTS ---")
    for items in deployed_items:
        print(f"\n- {items}")

master_registry = [
    'hover car',
    'battle armour',
    'dragon radar',
    'senzu pouch'
]

deployed_equipments = []

master_registry.reverse()

deploy_items(master_registry.copy(), deployed_equipments)

show_deployed_report(deployed_equipments)

master_registry.reverse()

print(f"\n{master_registry}")