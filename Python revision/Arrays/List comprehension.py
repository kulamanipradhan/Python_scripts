fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []

# for x in fruits:
#   if "a" in x:
#     newlist.append(x)

# print(newlist)

newcomlist = [x for x in fruits if "a" in x]
print(newcomlist)
notapple = [ x for x in fruits if x != "apple"]
print(notapple)
notbanana = [x if x !="banana" else "orange" for x in fruits]
print(notbanana)