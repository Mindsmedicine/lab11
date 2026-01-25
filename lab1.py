import math
# Problem 1
# Area of a circle with radius = 5
radius = 5
area = math.pi * radius ** 2
    print(area)

# Volume of a sphere with radius =3
radius = 3
volume = (4/3) * math.pi * (radius ** 3)
    print(volume)

# Hypotenuse of a right triangle with sides 3 and 4
a = 3
b = 4
c = math.sqrt(a**2 + b**2)
    print(c)

# Problem 2 String variable full name
full_name = "Jacksun Scott"
    print("Length of name:", len(full_name))

# Concatenate name
first_name = "Jacksun"
last_name = "Scott"
concatenated = first_name + " " + last_name
    print("Concatenated name:", concatenated)

# Convert to uppercase and lowercase
    print("Uppercase:", full_name.upper())
    print("Lowercase:", full_name.lower())

# Problem 3
age = 32
height = 5.8
weight = 135
    print("Age type:", type(age))
    print("Height type:", type(height))
    print("Weight type:", type(weight))

height_inches = height * 12
bmi = (weight / (height_inches ** 2)) * 703
    print("BMI:", bmi)