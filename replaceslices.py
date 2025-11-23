numbers = list((0,1,2,3,4,5,6,7))
# We are going to replace the indexes 2 and 3:
numbers[2:4] = (0,0,0,0)
print(numbers)
numbers[2:6] = []
print(numbers)
print(numbers[::2])
# As the slice has three items, we need to replace it with exactly three items
numbers[::2] = ["hello","to","you"]
print(numbers)