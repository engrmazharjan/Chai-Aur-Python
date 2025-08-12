while True:
    number = int(input("Provide me a number between 1 and 10: "))
    if number >= 1 and number <= 10:
        print(f"The number {number} is valid, Thank you!")
        break
    else:
        print(f"The number {number} is invalid, Please try again!")