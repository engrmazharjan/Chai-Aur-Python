items = ["apple", "banana", "cherry", "date", "elderberry", "grape", "honeydew", "kiwi", "lemon", "banana", "date"]

unique_items = set()

for item in items:
    if item in unique_items:
        print(f"The item {item} is not unique")
        break
    unique_items.add(item)

