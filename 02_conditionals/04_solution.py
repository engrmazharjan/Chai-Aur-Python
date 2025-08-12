fruit = "Banana"
color = input("Provide me a color (Green, Yellow, Brown) for Banana: ").lower()

if fruit == "Banana":
    if color == "green":
        print("Unripe Banana")
    elif color == "yellow":
        print("Ripe Banana")
    elif color == "brown":
        print("Overripe Banana")
    else:
        print("Invalid color for Banana")
else:
    print("Invalid fruit")



