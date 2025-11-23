def convert(*args):
    list_args = []
    for n in args:
        list_args.append(n**2)
    return list_args
print(convert(2,7,6))