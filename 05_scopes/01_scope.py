user_name = "John"

def function1():
    user_name = "Jane"
    print(user_name)

function1()
print(user_name)

def closure_function(x):
    def inner_function(y):
        return x ** y
    return inner_function

result = closure_function(2)
print(result(5))

