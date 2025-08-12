weather = input("Provide me a weather (Sunny, Rainy, Snowy): ").lower()

if weather == "sunny":
    activity = "wear a t-shirt and shorts and go for a walk"
elif weather == "rainy":
    activity = "wear a raincoat and take an umbrella or stay at home and read a book"
elif weather == "snowy":
    activity = "wear a warm coat and take a scarf or stay at home and watch a movie"
else:
    activity = "stay at home and read a book"

print(f"Today's activity is: {activity}")



