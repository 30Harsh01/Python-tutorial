'''
There are three numeric types in Python:

int
float
complex
'''

x = 1    # int
y = 2.8  # float
z = 1j   # complex

print(type(x))
print(type(y))
print(type(z))


# Intergers
x = 1
y = 35656222554887711
z = -3255522

print(type(x))
print(type(y))
print(type(z))



# Float
x = 1.10
y = 1.0
z = -35.59

print(type(x))
print(type(y))
print(type(z))



x = 35e3
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))




# Complex
x = 3+5j
y = 5j
z = -5j

print(type(x))
print(type(y))
print(type(z))


# Random Number
'''
Python does not have a random() function to make a random number, but Python has a built-in module called random that can be used to make random numbers:
'''

import random
print(random.randrange(1, 10))