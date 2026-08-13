'''
Strings in python are surrounded by either single quotation marks, or double quotation marks.

'hello' is the same as "hello".

You can display a string literal with the print() function:


'''

print("Hello")
print('Hello')

a = "Hello"
print(a)



# Multiline Strings
# You can assign a multiline string to a variable by using three quotes:

a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)
# or with 3 single quptes
a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)




'''
Strings are Arrays
Like many other popular programming languages, strings in Python are arrays of unicode characters.

However, Python does not have a character data type, a single character is simply a string with a length of 1.

Square brackets can be used to access elements of the string.

'''

a = "Hello, World!"
print(a[1])


# Looping Through a String

for i in "harsh":
    print(i)


# Get the len og the string
harsh = "harsh"
print("harshlen",len(harsh))


# Check String
# To check if a certain phrase or character is present in a string, we can use the keyword in.

harsh = "harshnew"
print("check string", "harshne" in harsh)



string = "harsh is best"
if("s best" in string):
    print("true")


txt = "The best things in life are free!"
print("expensive" not in txt)

if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")



# Python - Slicing Strings
'''
Slicing
You can return a range of characters by using the slice syntax.

Specify the start index and the end index, separated by a colon, to return a part of the string.
'''

b = "Hello, World!"
print(b[2:9])     #excluded

# Slice From the Start
b = "Hello, World!"
print(b[:5])

# Slice To the End
b = "Hello, World!"
print(b[2:])


# Negative Indexing
# Use negative indexes to start the slice from the end of the string:

b = "Hello, World!"
print(b[-5:-2])    #excluded



# Python - Modify Strings
a = "   Hello, World!"
print(a.upper())
print(a.lower())
print(a.strip()) # returns "Hello, World!"


# Replace String

a = "Hellh, World!22"
print(a.replace("H", "J"))     # remove only first occurance



# Split Methods
# The split() method returns a list where the text between the specified separator becomes the list items.
a = "apple,banana,orange"
print(a.split(","))   # returns ['apple', 'banana', 'orange']

# split() with maxsplit
# The maxsplit parameter controls how many splits occur.
a = "one-two-three-four"
print(a.split("-", 2))   # returns ['one', 'two', 'three-four']

# rsplit()
# The rsplit() method splits the string starting from the right side
a = "one-two-three-four"
print(a.rsplit("-", 1))   # returns ['one-two-three', 'four']


# String Concatenation
a = "Hello"
b = "World"
c = a + b
print(c)


# To add a space between them, add a " ":

a = "Hello"
b = "World"
c = a + " " + b
print(c)

# Python - Format - Strings
# F-Strings
age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
txt = f"the prize of bananas are {price}"
print(txt)

txt = f"The price is {price:.2f} dollars"
print(txt)

txt = f"The price is {20 * 59} dollars"
print(txt)



# Excape characters
# \" – Double Quote


a = "He said \"Hello\" to me"
print(a)

# \' – Single Quote
a = 'It\'s a sunny day'
print(a)

# \\ – Backslash -> Used to print a backslash.
a = "This is a backslash: \\"
print(a)

# \n – New Line
a = "Hello\nWorld"
print(a)

# \t – Tab Space -> Adds a tab space between text.
a = "Hello\tWorld"
print(a)

# \r – Carriage Return -> Moves the cursor to the beginning of the line.
a = "Hello\rWorld"
print(a)



# \b – Backspace
a = "Hello\bWorld"
print(a)


# \f – Form Feed -> Adds a form feed character
a = "Hello\fWorld"
print(a)

# \ooo – Octal Value -> Represents a character using octal value.
a = "\110\145\154\154\157"
print(a)

# \xhh – Hex Value -> Represents a character using hexadecimal value.
a = "\x48\x65\x6c\x6c\x6f"
print(a)

# String Methods
# Note: All string methods return new values. They do not change the original string.
"""
capitalize()	Converts the first character to upper case
casefold()	Converts string into lower case
center()	Returns a centered string
count()	Returns the number of times a specified value occurs in a string
encode()	Returns an encoded version of the string
endswith()	Returns true if the string ends with the specified value
expandtabs()	Sets the tab size of the string
find()	Searches the string for a specified value and returns the position of where it was found
format()	Formats specified values in a string
format_map()	Formats specified values in a string
index()	Searches the string for a specified value and returns the position of where it was found
isalnum()	Returns True if all characters in the string are alphanumeric
isalpha()	Returns True if all characters in the string are in the alphabet
isascii()	Returns True if all characters in the string are ascii characters
isdecimal()	Returns True if all characters in the string are decimals
isdigit()	Returns True if all characters in the string are digits
isidentifier()	Returns True if the string is an identifier
islower()	Returns True if all characters in the string are lower case
isnumeric()	Returns True if all characters in the string are numeric
isprintable()	Returns True if all characters in the string are printable
isspace()	Returns True if all characters in the string are whitespaces
istitle()	Returns True if the string follows the rules of a title
isupper()	Returns True if all characters in the string are upper case
join()	Joins the elements of an iterable to the end of the string
ljust()	Returns a left justified version of the string
lower()	Converts a string into lower case
lstrip()	Returns a left trim version of the string
maketrans()	Returns a translation table to be used in translations
partition()	Returns a tuple where the string is parted into three parts
replace()	Returns a string where a specified value is replaced with a specified value
rfind()	Searches the string for a specified value and returns the last position of where it was found
rindex()	Searches the string for a specified value and returns the last position of where it was found
rjust()	Returns a right justified version of the string
rpartition()	Returns a tuple where the string is parted into three parts
rsplit()	Splits the string at the specified separator, and returns a list
rstrip()	Returns a right trim version of the string
split()	Splits the string at the specified separator, and returns a list
splitlines()	Splits the string at line breaks and returns a list
startswith()	Returns true if the string starts with the specified value
strip()	Returns a trimmed version of the string
swapcase()	Swaps cases, lower case becomes upper case and vice versa
title()	Converts the first character of each word to upper case
translate()	Returns a translated string
upper()	Converts a string into upper case
zfill()	Fills the string with a specified number of 0 values at the beginning
"""

