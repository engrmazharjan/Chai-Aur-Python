# Create a decorator to print the function name and the values of its arguments every time the function is called.

def print_function_name_and_arguments(func):
    def wrapper(*args, **kwargs):
        print(f"Function: {func.__name__}")
        args_values = ", ".join(str(arg) for arg in args)
        kwargs_values = ", ".join(f"{key}={value}" for key, value in kwargs.items())
        print(f"Arguments: {args_values}")
        print(f"Keyword Arguments: {kwargs_values}")
        return func(*args, **kwargs)
    return wrapper

@print_function_name_and_arguments
def example_function(a, b, c):
    print(f"a: {a}, b: {b}, c: {c}")

example_function(1, 2, 3)