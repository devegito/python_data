prompt = "\nEnter a power level to analyze"
prompt += "\nEnter 'quit' to power down the scouter: "

scouter_active = True
while scouter_active:
    power_reading = input(prompt)
    if power_reading == 'quit':
        scouter_active = False
    else:
        print(f"Scouter Analysis: Power level recorded at {power_reading}")