guests = [
    'bulma',
    'master roshi',
    'krillin',
    'king kai',
    'vegeta',
    'gohan'
]
print("Oh no! The new table won't arrive in time, I can only invite two people for dinner,\n")

removed_guests = guests.pop()
print(f"Sorry, {removed_guests.title()}, I can't invite you to the dinner.")

removed_guests = guests.pop()
print(f"Sorry, {removed_guests.title()}, I can't invite you to the dinner.")

removed_guests = guests.pop()
print(f"Sorry, {removed_guests.title()}, I can't invite you to the dinner.")

removed_guests = guests.pop()
print(f"Sorry, {removed_guests.title()}, I can't invite you to the dinner.")

print(f"Dear {guests[0].title()}, you are still invited to dinner!")
print(f"Dear {guests[1].title()}, you are still invited to dinner!")

del guests[0]
del guests[0]
print(guests)