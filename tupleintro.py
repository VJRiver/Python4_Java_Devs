stuff = ("charles", 7, 8.2, True, False, "Cats")
print(stuff[0])
item0, item1, item2, item3, item4, item5 = stuff
print(item0, item1, item2, item3, item4, item5)
person, number1, number2, *other = stuff
print(person, number1, number2, other)

elements = "Cat", "Charles", 7, 8.2, True
print(elements)
element = "Cat",
print(element)