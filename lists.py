fruits = ["apple", "orange", "mango"]
fruits += ["melon"]
print(fruits)

fruits[0] = 'strawberry'
print(fruits)
fruits.append("pear")
print(fruits)
fruits.extend(("kiwi", 2.5))
print(fruits)
fruits.insert(2, 75)
print(fruits)
# Casting to tuple
fruits_tuple = tuple(fruits)
print(fruits_tuple)
# Casting to list
fruits_list = list(fruits_tuple)
print(fruits_list)
