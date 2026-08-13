'''
Python has the following data types built-in by default, in these categories:

Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType
'''

# Example

x = "Hello World"
print(x, type(x))

x = 20
print(x, type(x))

x = 20.5
print(x, type(x))

x = 1j
print(x, type(x))

x = ["apple", "banana", "cherry"]
print(x, type(x))

x = ("apple", "banana", "cherry")
print(x, type(x))

x = range(6)
print(x, type(x))

x = {"name" : "John", "age" : 36}
print(x, type(x))

x = {"apple", "banana", "cherry"}
print(x, type(x))

x = frozenset({"apple", "banana", "cherry"})
print(x, type(x))

x = True
print(x, type(x))

x = b"Hello"
print(x, type(x))

x = bytearray(5)
print(x, type(x))

x = memoryview(bytes(5))
print(x, type(x))

x = None
print(x, type(x))



