"""
Write a function called 'match' that accepts a string as an argument and returns a dictionary in which the keys are all the words in the text that begin with the letter 'o' and the values are the lengths of the keys. The function should be case insensitive.
"""

import re
def match(text):
    result = re.findall(r"(\w+)", text)
    word_dict = {
        word: len(word)
        for word in result if word.lower().startswith('o')}
    
    return word_dict


print(match("Oye que está sucediendo? Olla de omelette"))