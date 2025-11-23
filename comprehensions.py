# Instead of typing out the numbers, we create the items with a for loop
numbers = [i for i in range(0,5)]
print(numbers)
# Squaring the i to create a list of powers of two
numbers = [i**2 for i in range(0,5)]
print(numbers)
# Copying a list without the copy function
animals1 = ["cat", "mouse", "dog", "badger"]
print(animals1)
animals2 = [animal for animal in animals1]
print(animals2)
# Creating a list with the lengths of all the words in animals1
lengths = [len(animal) for animal in animals1]
print(lengths)