places = [
    'kame house',
    'korin tower',
    'hyperbolic time chamber',
    'king kai planet',
    'beerus planet'
]
print("original order:")
print(places)

print("\nAlphabetical order (sorted):")
print(sorted(places))

print("\nConfirm original order is unchanged:")
print(places)

print("\nReverse alphabetical order (sorted):")
print(sorted(places, reverse=True))

print("\nConfirm original order is still unchanged:")
print(places)

places.reverse()
print("\nReversed order:")
print(places)

places.reverse()
print("\nBack to original order:")
print(places)