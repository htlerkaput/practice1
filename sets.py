#=------my example------=


thisset = {"apple", "banana", "cherry", False, True, 0}



print(thisset)
print(len(thisset))
print(type(myset))
print("banana" in thisset)
thisset.add("orange")

thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

thisset.update(tropical)


thisset.remove("banana")

thisset.discard("banana")



#looping

for x in thisset:
  print(x)


#union
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
#or set3 = set1 | set2

print(set3)


#intersection


set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.intersection(set2)

#or set3 = set1 & set2


set3 = set1 - set2
