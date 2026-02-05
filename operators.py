#w3 example

x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)


#my example

x = 15
y = 4

print(x + y)   # сложение
print(x - y)   # вычитание
print(x * y)   # умножение
print(x / y)   # деление (возвращает float)
print(x % y)   # остаток от деления
print(x ** y)  # возведение в степень
print(x // y)  # целочисленное деление (без остатка)





#-----------------------------------------



#w3 example

numbers = [1, 2, 3, 4, 5]
count = len(numbers)
if count > 3:
    print(f"List has {count} elements")

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")


#my example

numbers = [1, 2, 3, 4, 5]
count = len(numbers)
if count > 3:
    print(f"List has {count} elements")




#-----------------------------------------


#my example
x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


#-----------------------------------------


#my example

x = 6

print(x > 0 and x < 10)
print(x < 5 or x > 10)
print(not(x > 3 and x < 10))


#-----------------------------------------


#w3 example
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

#my example

a = [1, 2, 3]
b = a
c = a[:]
d = list(a)
e = a + []

print(a is b)   # 1
print(a is c)   # 2
print(a == c)   # 3
print(a is d)   # 4
print(a == d)   # 5
print(a is e)   # 6
print(a == e)   # 7




#-----------------------------------------



#my example

zhemister = ["apple", "banana", "cherry"]

print("banana" in zhemister)
print("pineapple" not in fruits)

text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)



#-----------------------------------------



