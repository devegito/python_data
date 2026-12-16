def heal_warrior(warrior_name, injury):
    """Treat a Z-Fighter inside Capsule Corp's Healing Pod."""
    print(f"\nPlacing {warrior_name.title()} inside the healing Pod...")
    print(f"\nTreating {warrior_name.title()}'s {injury.title()}!")

heal_warrior('goku', 'exhaustion')
heal_warrior('vegeta', 'broken arm')
heal_warrior('Ki depletion', 'gohan')