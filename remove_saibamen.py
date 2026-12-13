enemies = [
    'saibaman',
    'frieza',
    'saibaman',
    'cell',
    'saibaman',
    'buu'
]

print(f"Original List:\n\t{enemies}")

while 'saibaman' in enemies:
    enemies.remove('saibaman')
print(f"\nNew List:\n\t{enemies}")