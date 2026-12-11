current_rep = 0
while current_rep < 100:
    current_rep += 1
    if current_rep % 2 == 0:
        continue
    else:
        print(f"Goku unleashed Ki Blast #{current_rep}")