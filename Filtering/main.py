fruits = ["apple", "orange", "banana", "grape", "pear"]
# We want to filter in all of the fruits that contain the letter "e" 
fruits = filter(lambda s: "e" in s, fruits)
print(list(fruits)) # We leave out "banana" as it does not contain "e"