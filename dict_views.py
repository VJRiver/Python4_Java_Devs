people = {
    "Bob": 42,
    "Steve": 25,
    "Sue": 53,
}

# Let's save the containers of these keys, values and items in variables
keys = people.keys()
values = people.values()
items = people.items()
print('-----------------------------------')
# Let's see what these variables contain
print(keys)
print(values)
print(items)
print('-----------------------------------')
# Let's have a look to their types
print(type(keys))
print(type(values))
print(type(items))
print('-----------------------------------')
# We can see they have classes other than lists, sets or tuples. The advantage is
# that they automatically update. If we create a list out of the dictionary
# and then remove an item, if we print the list, it will not be updated
# while actual dictionary will be, due to the special class this uses

# Create a list out of the dict
items_list = list(items)
print(items)
del people["Steve"]
print('-----------------------------------')
# Looking at the list vs the actual dictionary
print(items_list)
print(items)