import random


items = ["1","2","3","4","5","6","7","8"]

print(type(items))


item2 = list(range(1,100))
print(item2)


print(item2[1:10:2])


print(items * 2)

items3 = ["test12","test1","test13","test1","test14","test15","8"]
#items3.remove("test1")

# del items3[0]
print(items3)

print(items3.index("test1"))


print(items3.count("test1"))

print(items3.index("test1", 2))
