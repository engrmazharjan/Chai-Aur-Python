number = input("Provide me a number to check if it is prime: ")
number = int(number)

is_prime = True

if number <= 1:
    is_prime = False
else:
    for i in range(2, number):
        if (number % i) == 0:
            is_prime = False
            break

if is_prime:
    print(f"The number {number} is prime")
else:
    print(f"The number {number} is not prime")