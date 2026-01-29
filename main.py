print("Hello World")
print("Have a good day.")
print("Learning Python is fun!")
print(3 + 3)
print(2 * 5)

#This is comment

"""
This is a comment
written in
more than just one line
"""

x = 5
y = "John"
print(x)
print(y)

print(type(x))
print(type(y))


a = str(3)    # x will be '3'
b = int(3)    # y will be 3
c = float(3)  # z will be 3.0


x = "John"
# is the same as
x = 'John'


#Legal variables
myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"



m, n, o = "Orange", "Banana", "Cherry"
print(m)
print(n)
print(o)


#unpucking
fruits = ["apple", "banana", "cherry"]
e, f, g = fruits
print(e)
print(f)
print(g)



#x = "Python"
# y = "is"
# z = "awesome"
# print(x, y, z)




#global variable
l = "awesome"

def myfunc():
  global l
  l = "fantastic"

myfunc()

print("Python is " + l)



#data types
# x = "Hello World"	#str	
# x = 20	#int	
# x = 20.5	#float	
# x = 1j	#complex	
# x = ["apple", "banana", "cherry"]	#list	
# x = ("apple", "banana", "cherry")	#tuple	
# x = range(6)	#range	
# x = {"name" : "John", "age" : 36}	#dict	
# x = {"apple", "banana", "cherry"}	#set	
# x = frozenset({"apple", "banana", "cherry"})	#frozenset	
# x = True	#bool	
# x = b"Hello"	#bytes	
# x = bytearray(5)	#bytearray	
# x = memoryview(bytes(5))	#memoryview	
# x = None	#NoneType


#numbers
# x = 1    # int
# y = 2.8  # float
# z = 1j   # complex

#complex
#x = 3+5j
# y = 5j
# z = -5j



#to use random numbers use
import random
print(random.randrange(1, 10))




#casting
# x = int(1)   # x will be 1
# y = int(2.8) # y will be 2
# z = int("3") # z will be 3
# x = float(1)     # x will be 1.0
# y = float(2.8)   # y will be 2.8
# z = float("3")   # z will be 3.0
# w = float("4.2") # w will be 4.2
# x = str("s1") # x will be 's1'
# y = str(2)    # y will be '2'
# z = str(3.0)  # z will be '3.0'



#Multiline strings

h = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(h)
print(len(h))


for x in h:
  print(x)

txt = "The best things in life are free!"
if "free" in txt:
  print("Yes, 'free' is present.")

txt = "The best things in life are free!"
print("expensive" not in txt)




g = "Hello, World!"
print(g[2:5])
print(g[:5])
print(g[2:])
print(g[-5:-2])


print(b.upper())
print(b.lower())
print(b.strip()) 
print(b.replace("H", "J"))
print(b.split(","))


#formatting a string

age = 36
txtt = f"My name is John, I am {age}"
print(txtt)

price = 59
txt2 = f"The price is {price:.2f} dollars"
print(txt2)

#The escape character allows you to use double quotes when you normally would not be allowed:
txt = "We are the so-called \"Vikings\" from the north."



#methods

s = "hello world"


s.find("world")      # 6
s.rfind("l")         # 9
s.index("hello")     # 0
s.count("l")         # 3
s.startswith("he")   # True
s.endswith("ld")     # True
"abc".isalpha()      # True
"123".isdigit()      # True
"abc123".isalnum()   # True
"   ".isspace()      # True
"Hello".istitle()    # True
"HELLO".isupper()    # True
"hello".islower()    # True

words = ["Hello", "World"]
" ".join(words)           # 'Hello World'

v = "I like cats"
v.replace("cats", "dogs")  # 'I like dogs'

"42".zfill(5)      # '00042'


"My name is {} and I am {}".format(name, age)
# 'My name is Alex and I am 20'


u = "user@email.com"
u.partition("@")     # ('user', '@', 'email.com')
u.rpartition("@")    # ('user', '@', 'email.com')