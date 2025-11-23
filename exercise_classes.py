class Word:
    def __init__(self, text):
        self._text = text
    
    def __str__(self):
        return self._text
    
    # Here's where we implement the operator add, as it is not defined for strings
    def __add__(self, other):
        # We return a new object of this class, concatenating texts
        return Word(self._text + other._text) 
    
w1 = Word("Hello ")
w2 = Word("there")

w = w1 + w2     # Notice we didn't use the __add__ word here
print(w)