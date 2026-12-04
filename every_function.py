locations = [
    'namek',
    'earth',
    'vegeta',
    'yardrat',
    'kai realm'
]
print(f"Original list has {len(locations)} items: {locations}")

locations.append('beerus planet')
locations.insert(0, 'korin tower')
print(f"\nAfter append and insert: {locations}")

del locations[6]
popped_item = locations.pop()
locations.remove('earth')
print(f"\nPopped items: {popped_item}")
print(f"After del, pop, and remove: {locations}")

print(f"\nTemporarily sorted: {sorted(locations)}")
locations.reverse()
print(f"Reversed list: {locations}")
locations.sort()
print(f"Permanently sorted: {locations}")