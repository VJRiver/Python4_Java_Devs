value = 7
try:    
    assert value > 8, "Assertion Error!"
except AssertionError as a:
    print(a)