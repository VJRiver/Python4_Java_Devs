months = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March",
}
print(months["Jan"])
months["Apr"] = "April"
print(months)
months.update({"May":"May", "Jun":"June"})
print(months)
# We can iterate on a dictionary in several ways:
# Iterate to show key only:
for month in months:
    print(month)
print("----------------------------------------")
# To show key-value pairs:
for month in months:
    print(month, months[month])
print("----------------------------------------")
# Another way of iterating to show key-values:
for month in months.keys():
    print(month, months[month])
print("----------------------------------------")
# Iterate to get the values only
for month in months.values():
    print(month)
print("----------------------------------------")
# We can also get the key-value pairs as tuples to use them
for month in months.items():
    print(month)
print("----------------------------------------")
# We can get the key and value out of a tuple in pairs
for month in months.items():
    print(month[0], month[1])
print("----------------------------------------")
# Or we can get the as tuples and then unpacking them
# (Although I don't know how to use them)
for abbrev, name in months.items():
    print(abbrev, name)
print("----------------------------------------")
# We can also use the boolean operator in to see if a key is in a dict
print("Jan" in months)  # True
print("Oct" in months)  # False
print("----------------------------------------")
