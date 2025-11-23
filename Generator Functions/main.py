def PowersOfTwo():
    for i in range(8):
        yield 2**i

for x in PowersOfTwo():
    print(x)            # Here is the iterable

# To see what was returned by PowersOfTwo() - Don't forget the parenthesis -
print(type(PowersOfTwo()))

print(list((lambda y: range(y))(4)))