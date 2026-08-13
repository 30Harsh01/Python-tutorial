a = 3
b = "harsh"
c = str(23)
d = int(33)


print(a, b, c, d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))



# python is case sensitivea = 4
A = "Sally"
print(a, A)

#A will not overwrite a




# variable names
"""
Rules for Python variables:
A variable name must start with a letter or the underscore character
A variable name cannot start with a number
A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
Variable names are case-sensitive (age, Age and AGE are three different variables)
A variable name cannot be any of the Python keywords.
"""

# legal examples
myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"


x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

# Reassign ablve values
x = y = z = "Orange"
print(x)
print(y)
print(z)


fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)



print(x,y,z)
print(x+y+z)    #concatnate string


# below code will gie error
'''
x = 5
y = "John"
print(x + y)
'''



# But not this one
x = str(5)   #type change to string
y = "John"
print(x + y)




# gloval variables 

# to globalized the valiable we just need to pass one keyword name global 

global glob 

glob = 76


glob =93 #globals can be overwritten as well

print (glob)


x = "awesome"

def myfunc():
  x = "fantastic"
  print("Python is " + x)

myfunc()

print("Python is " + x)