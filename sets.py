numbers = {1,3,6,4}
print(numbers)
# You can iterate a set but the order cannot be predicted
for n in numbers:
    print(n)
# We can check if an item is in a set using the in operator
print(3 in numbers) # True
print(8 in numbers) # False
# To add individual items to the set, we use the add method
numbers.add(7)
print(numbers)
# To add collections, we use the update method
numbers.update([9,8])
print(numbers)
# To remove an item, we use the remove method. We need to pass the value. There is no point on trying to
# remove an item by index because sets are unordered. If we try to remove an item that is not in the set
# a Traceback will be thrown
numbers.remove(8)
print(numbers)
# If we want to remove an item that we are not sure if it exists in the set, we can use the discard method
# This way, if the item does not exist, it will fail silently
numbers.discard(33)
print(numbers)
# Another way of creating a set is using the set constructor, which is built in function
print(set([1, 2, 3]))
# Or we can use a generator expression, which is kind of like a list comprehension
print({n for n in range(5,8)})