def even_generator(limit):
    for i in range(0, limit + 1, 2):
        yield i

for i in even_generator(10):
    print(i)

# Create a generator that generates the squares of numbers
def square_generator(limit):
    for i in range(1, limit + 1):
        yield i ** 2

for i in square_generator(10):
    print(i)