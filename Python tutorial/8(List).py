"""
A Python list is a mutable, ordered collection of elements that can store multiple values of different data types.

Characteristics
1. Dynamic size
2. Can store different data types
3. Ordered and indexed (starting at 0)
4. Mutable (can be modified)
5. Allows duplicate values
"""

thislist = ["apple", "banana", "cherry"]
print(thislist)
print(len(thislist))

# The list() Constructor
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)


'''
Python Collections (Arrays)
There are four collection data types in the Python programming language:

List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
'''


# Access List Items
thislist = ["apple", "banana", "cherry"]
print(thislist[1])
# Negative Indexing
thislist = ["apple", "banana", "cherry"]
print(thislist[-1])


# Range of Indexes
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])      #Same work with negative indexing as welll (also last one is excluded)

# By leaving out the start value, the range will start at the first item: same as we did in string
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4])
# By leaving out the end value, the range will go on to the end of the list:
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:])


# Check if Item Exists
# To determine if a specified item is present in a list use the in keyword:

thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")


# Change Item Value
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)


# Change a Range of Item Values
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)


# Insert Items
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)



# Add List Items
# Append Items -> Append at last
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

# Insert Items
thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)

# Extend List -> To append elements from another list to the current list, use the extend() method.
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)


# The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).

thislist = ["apple", "banana", "cherry"]  #list
thistuple = ("kiwi", "orange")   #Tuple
thislist.extend(thistuple)
print(thislist)



# Remove List Items
# The remove() method removes the specified item.
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

# Note -> If there are more than one item with the specified value, the remove() method removes the first occurrence:

# Pop (Remove Specified Index)
# The pop() method removes the specified index.
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)

# Note-> If you do not specify the index, the pop() method removes the last item.
# Note -> The del keyword also removes the specified index:
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)
# The del keyword can also delete the list completely.
thislist = ["apple", "banana", "cherry"]
del thislist


# Clear the List

# The clear() method empties the list. The list still remains, but it has no content.
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)


# Python - Loop Lists
# You can loop through the list items by using a for loop:
thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)                # Print the data directly

# Loop Through the Index Numbers
# Use the range() and len() functions to create a suitable iterable.
# Note -> range alwayse gives you the int like 0 1 2 3 so we need to do like list[i] to print element
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])


# Using a While Loop
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

# Looping Using List Comprehension
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]




# List Comprehention

"""
List comprehension offers a shorter syntax when you want to create a new list based on the values of an existing list.

Example:

Based on a list of fruits, you want a new list, containing only the fruits with the letter "a" in the name.

Without list comprehension you will have to write a for statement with a conditional test inside:
"""

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

# using list comprehension

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)


# Syntax -> newlist = [expression for item in iterable if condition == True]
newlist = [x for x in fruits if x != "apple"]
print("NewList",newlist)
newlist = [x for x in fruits]
print("NewList",newlist)
newlist = [x for x in range(10)]
print("NewList",newlist)
newlist = [x for x in range(10) if x < 5]
print("NewList",newlist)
newlist = [x.upper() for x in fruits]
print("NewList",newlist)
newlist = ['hello' for x in fruits]
print("NewList",newlist)
newlist = [x if x != "banana" else "orange" for x in fruits]
print("NewList",newlist)

# Python - Sort Lists

# Sort the list alphabetically:
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)

# Sort the list numerically:
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

# Sort Descending -> To sort descending, use the keyword argument reverse = True:
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)


# Customize Sort Function
# You can also customize your own function by using the keyword argument key = function.
def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)


# More example related to same
# Sort Strings by Length
words = ["apple", "banana", "kiwi", "cherry"]
words.sort(key=len)
print(words)

# Sort Numbers by Distance from 10
nums = [5, 20, 3, 15, 8]
nums.sort(key=lambda x: abs(x-10))
print(nums)

# Sort Strings by Last Letter
words = ["apple", "banana", "kiwi", "cherry"]
words.sort(key=lambda x: x[-1])
print(words)

# Sort Dictionary List by Age
people = [
    {"name": "John", "age": 30},
    {"name": "Anna", "age": 25},
    {"name": "Mike", "age": 35}
]
people.sort(key=lambda x: x["age"])
print(people)

# Sort Tuples by Second Value
data = [(1,5), (2,3), (4,1), (3,2)]
data.sort(key=lambda x: x[1])
print(data)

# Sort Case-Insensitive
names = ["harsh", "Apple", "banana", "Cherry"]
names.sort(key=str.lower)
print(names)

# Case Insensitive Sort -> By default the sort() method is case sensitive, resulting in all capital letters being sorted before lower case letters:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)

# Luckily we can use built-in functions as key functions when sorting a list. So if you want a case-insensitive sort function, use str.lower as a key function:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

# Note -> sort() modifies the list in-place. If you want a new sorted list, use sorted().
nums = [4,1,3]
new_list = sorted(nums)
print(new_list)

# Reverse Order -> Reverse the order of the list items:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)


# Copy a List
# You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, and changes made in list1 will automatically also be made in list2.
list1 = [1, 2, 3]
list2 = list1
list1.append(4)
print(list1)
print(list2)

# Note:- the above code give same result of list1 and list2 snce they both are poinitng to same memory location

# Use the copy() method
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
thislist.append("harsh")
print(mylist)

# Using list() constructor
list2 = list(list1)
print(list2)

# Using slicing
list2 = list1[:]
print(list2)

# Python - Join Lists
# One of the easiest ways are by using the + operator.
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)


# Another way to join two lists is by appending all the items from list2 into list1, one by one:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
for x in list2:
  list1.append(x)
print(list1)

# Or you can use the extend() method, where the purpose is to add elements from one list to another list:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list1.extend(list2)
print(list1)

# Python - List Methods
"""
Method	    Description
append()	Adds an element at the end of the list
clear()	    Removes all the elements from the list
copy()	    Returns a copy of the list
count()	    Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	    Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	    Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	    Sorts the list
"""