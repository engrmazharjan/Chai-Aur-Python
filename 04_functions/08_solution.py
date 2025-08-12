def kwarg_function(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}", end=', ')
    print("\n")

kwarg_function(name='John', age=30, city='New York')
kwarg_function(name='Jane', age=25, city='Los Angeles')
kwarg_function(name='Jim', age=35, city='Chicago')
kwarg_function(name='Jill', age=28, city='San Francisco')
kwarg_function(name='Jack', age=32, city='Boston')
kwarg_function(name='Jill', age=28, city='San Francisco')