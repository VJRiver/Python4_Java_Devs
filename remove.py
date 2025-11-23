numbers = [0,1,2,3,4,5,6,7]
print(numbers)
numbers.remove(4)
print(numbers)
# Removing the last item
numbers.pop()
print(numbers)
# Removing the 2nd index
value = numbers.pop(2)
print(value)
print(numbers)
# Removing with del
del numbers[1]
print(numbers)
# Deleting the list
numbers.clear()
print(numbers)