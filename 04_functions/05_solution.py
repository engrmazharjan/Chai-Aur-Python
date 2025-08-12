# Write a function that greets a user. If no name is provided, it should greet with the default name

def greet(name = 'John'):
    return f"Hello {name}!"


print(greet())
print(greet('Jane'))