import math
name = "Jacksun"
age = 32
height = 5.8
favorite_color = "purple"

print (name)
print (age)
print (height)
print (favorite_color)

print (name, age, height, favorite_color)
# yes it adds a space between the variables

print(f"Hello: My name is {name}, my favorite color is {favorite_color}, my age is {age:d}, and my height is {height:.1f}!")

print(f"""
Name: {name}
Age: {age}
Height: {height:.1f}
Favorite color: {favorite_color}
""")
# Adding extra spaces just indents the line

radius = 5
circle_area = math.pi * radius ** 2
print(f"{circle_area:.1f}")

print(f"The square root of my age is {math.sqrt(radius):.1f}")
print(f"The sin of my height is {math.sin(radius):.1f}")
print(f"The cos of my height is {math.cos(radius):.1f}")

print(f"The sum of age and 5 is {age + 5}")
print(f"The difference between my height and 4 is {math.fabs(age - 4):.1f}")
print(f"The product of my age and height is {(age * height):.1f}")
print(f"The quotient of my height and 5 and my age is {(age * 5):.1f}")
print(f"The remainder of my age divided by 3 is {(age / 3):.1f}")
print(f"My age raised to the power of 2 is {math.pow(age,2):.1f}")

fahrenheit = float(input("Enter a temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5 / 9
print(f"The temperature in Celsius is {celsius:.1f}\u00b0C")

