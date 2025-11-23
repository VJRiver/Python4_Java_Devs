try:
    d = {}
    d["Hello"]  # This dictionary key does not exist
    print(1/0)
except ZeroDivisionError as zde:
    print("Failed!", zde)
# We are going to catch any exception that may occur (inherits from Exception)
except Exception as e:
    print("Caught exception ", type(e))
finally:
    print("Finally!")