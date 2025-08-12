numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -1, -3, -5, -7, -9]
positive_number_count = 0

for number in numbers:
    if number >= 0:
        positive_number_count += 1

print(f"The number of positive numbers is {positive_number_count}")
