# Implement a decorator that catches the return values of a function, so that when it's called with the
# same arguments, the cached value is returned instead of re-executing the function.

import time


def cache(func):
    cache_dict = {}
    def wrapper(*args, **kwargs):
        key = (args, frozenset(kwargs.items()))
        if key in cache_dict:
            return cache_dict[key]
        result = func(*args, **kwargs)
        print(f"Caching result for {key}: {result}")
        cache_dict[key] = result
        return result
    return wrapper

@cache
def example_function(a, b, c):
    print(f"Executing example_function with arguments: {a}, {b}, {c}")
    time.sleep(4)
    return a + b + c

print(example_function(1, 2, 3))
print(example_function(1, 2, 3))