class PowersOfTwo:
    def __iter__(self):
        self._value = 1     # Initializing the variable
        return self         # Returning itself

    def __next__(self):
        self._value *= 2    # The operation we want to perform in each iteration

        # We need to stop iteration so we don't run out of memory
        if self._value > 100:
            raise StopIteration
        return self._value  # The result

for i in PowersOfTwo():
    print(i)