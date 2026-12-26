def distribute_senzu_rations(urgency_level, *injured_fighters):
    print(f"\n--- Battle Urgency Level ---\n- {urgency_level.title()}")
    for fighter in injured_fighters:
        print(f"{fighter.title()} has recieved a Senzu Bean!")


distribute_senzu_rations(
    'moderate',
    'yamcha'
)

distribute_senzu_rations(
    'critical',
    'goku',
    'vegeta',
    'gohan'
)