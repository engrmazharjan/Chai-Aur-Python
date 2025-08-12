number = input("Provide me a number: ")
number = int(number)

for i in range(1, 11):
    if i == 5:
        continue
    print(f"{number} * {i} = {number * i}")


    