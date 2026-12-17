def heal_warrior(warrior_name, injury):
    """Treat a Z-Fighter using explicit keyword arguments."""
    print(f"\nPlacing {warrior_name.title()} inside the healing Pod...")
    print(f"\nTreating {warrior_name.title()}'s {injury.title()}!")

heal_warrior(warrior_name='vegeta', injury='broken arm')