class Machine:
    def __init__(self):
        print("Machine constructor")    # Parent class constructor

class Car(Machine):
    def __init__(self):
        super().__init__()              # Calling the parent's class constructor
        print("Car constructor")        # Child class' constructor

c = Car()