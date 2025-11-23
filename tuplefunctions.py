animals = 7,6,5,4,3,2,1,4
print(len(animals))
print(max(animals))
print(min(animals))

# To count the number of appearances of an item (in this case, 4)
print(animals.count(4))
# To find the index of an item (when it first appears)
print(animals.index(4)) # If we try to find the index of an item that does not exist, we get an error
print("---------------------------------------------------")

text = "It was the best of times"
print(len(text))
print(max(text))
print(min(text))

print(text.count("e"))
print(text.index("w"))