days = {
    "Mon": "Monday",
    "Tue": "Tuesday",
    "Wed": "Wednesday",
    "Thu": "Thursday",
    "Fri": "Friday",
    "Sat": "Saturday",
    "Sun": "Sunday",
}
# Deleting an item using the del function
del days["Mon"]
print(days)
# Popping a specified item (it returns the value so we can save it in a variable)
Jueves = days.pop("Thu")
print(Jueves)
print(days)
# Popping the last item (it also returns that item but as a key-value pair)
Domingo = days.popitem()
print(Domingo)
print(days)
# To clear the whole dictionary, there are two ways:
days.clear()
# or
days = {}
print(days)