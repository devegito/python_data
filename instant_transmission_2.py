prompt = "\nEnter a planet Goku should travel to."
prompt += "\n(Enter 'quit' to use Instant Transmission and return back to Earth): "

while True:
    planet = input(prompt)
    if planet == 'quit':
        break
    else:
        print(f"Goku is traveling to planet {planet}!")

print("Goku uses Instant Transmission and returns back to Earth!")