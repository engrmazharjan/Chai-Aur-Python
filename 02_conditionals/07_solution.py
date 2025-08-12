order_size = input("Provide me an order size (Small, Medium, Large): ").lower()
extra_shot = input("Do you want an extra shot? (Yes, No): ").lower()

if extra_shot == "yes":
    coffee = order_size + " coffee with an extra shot"
else:
    coffee = order_size + " coffee"

print(f"Your order is {coffee}")