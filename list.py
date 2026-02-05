# -------My examples--------


list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]


thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist)
print(len(thislist))
print(thislist[1])
print(thislist[-1])
print(thislist[2:5])
print(thislist[:4])
print(thislist[2:])
print(thislist[-4:-1])

if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")

thislist[1:3] = ["blackcurrant", "watermelon"]

thislist.insert(2, "watermelon")
thislist.insert(1, "orange")

tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)


thislist.remove("banana")
thislist.pop(1)

del thislist[0]


for x in thislist:
  print(x)

#or

for i in range(len(thislist)):
  print(thislist[i])

#or even

i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

#or

[print(x) for x in thislist]


thislist.sort()
thislist.sort(reverse = True)
thislist.sort(key = str.lower)
thislist.reverse()


#coping
mylist1 = thislist.copy()
mylist2 = list(thislist)
mylist3 = thislist[:]

thislist.clear()



list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

list1.extend(list2)
print(list1)