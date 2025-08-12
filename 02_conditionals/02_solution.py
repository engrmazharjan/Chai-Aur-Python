age = input("Provide me an age: ")
day = input("Provide me a day: ").lower()
# price = 
age = int(age)

price = 12 if age >= 18 else 8

if day == "wednesday":
    price -= 2

print(f"Ticket price for you is ${price}")
