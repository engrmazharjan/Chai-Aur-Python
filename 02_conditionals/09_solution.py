# Leaf year program

year = input("Provide me a year: ")
year = int(year)

if year % 4 == 0 and year % 100 != 0:
    message = "is a leaf year"
elif year % 400 == 0:
    message = "is a leaf year"
elif year % 400 != 0:
    message = "is not a leaf year"
else:
    message = "is not a leaf year"

print(f"{year} {message}")
