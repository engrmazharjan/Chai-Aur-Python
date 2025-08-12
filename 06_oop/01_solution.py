class Car:
    total_cars = 0
    
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
        Car.total_cars += 1

    def get_brand(self):
        return self.__brand
    
    def full_name(self):
        return f"{self.__brand} {self.model}"

    def fuel_type(self):
        return "Petrol or Diesel"

my_car = Car("Toyota", "Camry")
print(f"Car Brand: {my_car.get_brand()} - Car Model: {my_car.model}")

my_new_car = Car("BMW", "X5")
print(f"Car Brand: {my_new_car.get_brand()} - Car Model: {my_new_car.model}")

print(f"Full Name: {my_new_car.full_name()} - Fuel Type: {my_new_car.fuel_type()}")
print(f"Full Name: {my_car.full_name()} - Fuel Type: {my_car.fuel_type()}")

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
    
    def fuel_type(self):
        return "Electric Battery/Electric Charge"

    def full_name(self):
        return f"{self.get_brand()} {self.model} - Battery Size: {self.battery_size}"

my_electric_car = ElectricCar("Tesla", "Model S", "100 kWh")
print(f"Full Name: {my_electric_car.full_name()} - Fuel Type: {my_electric_car.fuel_type()}")


print(f"Total Cars: {Car.total_cars}")
