number = input("Provide me a number: ")
number = int(number)
input_number = number

factorial = 1

while number > 0:
    factorial *= number
    number -= 1

print(f"The factorial of {input_number} is {factorial}")

# for i in range(1, number + 1):
#     factorial *= i

# print(f"The factorial of {number} is {factorial}")