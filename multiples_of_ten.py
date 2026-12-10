gravity = int(input("Enter how much gravity you want to train in? : "))

if gravity % 10 == 0:
    print(f"\n{gravity}x is a multiple of 10! Gravity Chamber calibrated!")

else:
    print(f"\n{gravity}x is not a multiple of 10! Gravity Chamber calibration failed!")