fruits = ("apple", "pear", "orange")
days = ("Mon", "Tue", "Wed")

# Enumerating iterable items
for i, fruit in enumerate(fruits):
    print(i, fruit)

print('---------------------------------------')

# zipping items from two containers
for fruit, day in zip(fruits, days):
    print(fruit, day)
