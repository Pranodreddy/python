"""Examples of Python variables and basic data types."""

from array import array

# Strings
name = "Pranod"

# Integers and floats
age = 25
height_m = 1.75

# Booleans
is_learning_python = True

# A dictionary (a mapping of keys to values)
scores_map = {"math": 95, "science": 88}

# A list (an ordered, changeable collection)
favorite_colors = ["blue", "green", "purple"]

# An array stores values of the same type
temperatures = array("f", [18.5, 21.0, 19.5])

# A variable can be updated
age = age + 1

print(name)
print(age)
print(height_m)
print(is_learning_python)
print(scores_map)
print(favorite_colors)
print(temperatures)

