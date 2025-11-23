class Machine:
    count = 0
    def __init__(self):
        Machine.count += 1     # We need to use the class name first

Machine()
Machine()
print(Machine.count)