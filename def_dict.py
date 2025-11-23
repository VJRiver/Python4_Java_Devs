from collections import defaultdict
people = {
    "Bob": 42,
    "Steve": 25,
    "Sue": 53,
}
print(people.get("Bob"))
# Using a non-existing value
print(people.get("Ethel", "Key does not exist"))

days = defaultdict(str)
# Adding values to the 'days' dictionary
days.update({"Mon": "Monday", "Tue": "Tuesday"})
# Printing the whole dictionary
print(days)
# Retrieving an existing item
print(days["Mon"])
# Retrieving a non-existing item
print(days["Wed"])