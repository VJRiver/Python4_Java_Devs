class Word:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text

class AddableWord(Word):
    def __add__(self, other):
        return self.text + ':' + other.text

aw1 = AddableWord("Energy")
aw2 = AddableWord("is out")
print(Word("Electricity"))
print(aw1 + aw2)