def sum_all_numbers(*args):
    return sum(args)

print(sum_all_numbers(1, 2, 3, 4, 5))
print(sum_all_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

# Create a function that takes a list of numbers and returns the average of the numbers

def average_of_numbers(*args):
    return sum(args) / len(args)

print(average_of_numbers(1, 2, 3, 4, 5))
print(average_of_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))