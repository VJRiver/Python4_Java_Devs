numbers1 = {2,4,6,7,8,9}
numbers2 = {2,4,6,1,3,5}
# union function: performs a set union
print(numbers1.union(numbers2))
# intersection function
print(numbers1.intersection(numbers2))
# difference function: takes values in numbers1 and remove any values in numbers2
print(numbers1.difference(numbers2))
# if we call the difference function in the other set, the result is different
print(numbers2.difference(numbers1))
# But if we want the symmetric difference (that will return all numbers that are not common for both sets)
# We can use the symmetric_difference function and it doesn't matter which set we call it on
# we will get the same items
print(numbers1.symmetric_difference(numbers2))
print(numbers2.symmetric_difference(numbers1))
# The boolean function issuperset will tell use if a set is a superset of another (obviously)
print({1,2,3}.issuperset({1,2,3}))
print({1,2,3,4,5}.issuperset({1,2,3}))
print({1,2,3}.issuperset({1,2,3,4}))
# and we also have the boolean funcion issubset
print({1,2,3}.issubset({1,2,3,4}))
# we can also find the difference of two sets using the minus sign, instead of using the difference function
print(numbers1 - numbers2)