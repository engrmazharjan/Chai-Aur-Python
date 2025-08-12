distance = input("Provide me a distance in km: ")
distance = int(distance)

if distance <= 3:
    message = "You should walk for"
    transport = "Walk"
elif distance <= 15:
    message = "You should use a bike for"
    transport = "Bike"
else:
    message = "You should use a car for"
    transport = "Car"

if transport == "Walk":
    print(f"{message} {distance} km")
elif transport == "Bike":
    print(f"{message} {distance} km")
else:
    print(f"{message} {distance} km")