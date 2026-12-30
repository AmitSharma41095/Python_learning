#11. Copy list -> 
# = assignment copies the reference not the value, if original changes copy also changes
# Shallow Copy - .copy

print("-----------------------------------------------------------------------------------------")
list1 = [1,4,7,8]
list2 = list1       #copy using assignment operator

print("Original :", list1)
print("copied :", list2)

print("Made changes in Copied")
list2.append(9)
print("Original :", list1)
print("copied :", list2)

print("-----------------------------------------------------------------------------------------")
list1 = [1,4,7,8]
list2 = list1.copy()       #using Shallow copy

print("Original :", list1)
print("copied :", list2)

print("Made changes in Copied")
list2.append(9)
print("Original :", list1)
print("copied :", list2)