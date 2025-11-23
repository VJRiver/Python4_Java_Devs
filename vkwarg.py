def details(name, **kwargs):
    print("Name", name)

    # printing the kwargs type
    print(type(kwargs))
    # printing the full kwargs contents
    print(kwargs)
    # accessing individual values
    if "height" in kwargs:
        print("Height:", kwargs["height"])
    # Iterating through the dictionary
    for key in kwargs:
        print(key, kwargs[key])


# Calling the function to assign names to the kwargs items
details("Sue", height=170, age=42)
