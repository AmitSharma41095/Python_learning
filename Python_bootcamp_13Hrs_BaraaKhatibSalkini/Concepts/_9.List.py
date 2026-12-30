#List - ordered collection of items
# Changable, Allow duplicate values

#1. Create a list - type of list
#2. list() - convert string to list
#3. Nested lists
#4. Access and Read list - indexing, slicing, List unpacking (aestrick *, underscore _)
#5. Analyze list (max(), min(), sum(), len())
#6. Completeness and Existence check (all(), any())
#7. Search and Count (count(), index())
#8. Add items - append(), insert(index,value)
#9. Remove - clear(), .remove(value), .pop(index)
#10. Update - list[index]=value
#11. Sorting list - .sort(), .sort(reverse=True)

print("-----------------------------------------------------------------------------------------")
print("-----------------------Create a list-----------------------------------------------------")
lst = ["Amit", "prachi", 3 , 4, 'A']
print(lst)                   #['Amit', 'prachi', 3, 4, 'A']
print(type(lst))             #<class 'list'>

letters = list("Hello Amit!")   #convert string to list
print(letters)                  #['H', 'e', 'l', 'l', 'o', ' ', 'A', 'm', 'i', 't', '!']
numbers = list(range(5))      #convert range to list
print(numbers)                 # [0, 1, 2, 3, 4]

matrix = [['a','b','c'],
          [1,2,3],
          [True,False]]   #nested list
print(matrix)   #[['a', 'b', 'c'], [1, 2, 3], [True, False]]

print("-----------------------------------------------------------------------------------------")
print("-----------------------Access and Read list----------------------------------------------")

lst = ["Amit", "prachi", 3 , 4, 'A']
print(lst[0])       #Amit
print(lst[-1])      #A

matrix = [['a','b','c'],
          [1,2,3],
          [True,False,True]]

print(matrix[1][2])     #3
print(matrix[0][1])     #b
print(matrix[2][1])     #False
print(matrix[-1][-2])   #False

#Slicing
print(lst[1:3])         #['prachi', 3]
print(lst[:3])          #["Amit", "prachi", 3]
print(lst[3:])          #[4, 'A']
print(lst[:])           #['Amit', 'prachi', 3, 4, 'A']

print(matrix[:2])       #[['a', 'b', 'c'], [1, 2, 3]]
print(matrix[1:])       #[[1, 2, 3], [True, False, True]]

print(matrix[2][:2])    #[True, False]
print(matrix[1][1:])    #[2, 3]

#Unpacking
person = ["Amit", 30, "QA Automation", "India"]
name = person[0]
age = person[1]
role = person[2]
country = person[3]
print(f"{name} {age} {role} {country}")
# if we have large elements in list assigning all to variables is not a good option so unpacking is used (good approach)

name, age, role, country = person
print("name =", name)
print("age =", age)
print("role =", role)
print("country =", country)

#Unpacking using aestrick
name, *details, country = person
print("name =", name)
print(details)
print("country =", country)

#unpacking using underscore _
name, *_, country = person
print("name =", name)
print("country =", country)

#Analyzing lists
num = [1,5,2,4,3]
print("max :", max(num))    #5
print("min :", min(num))    #1
print("Sum :", sum(num))    #15
print("len :", len(num))    #5

#all() - returns true if all values are true , any() - eturns true if any values is true
print("All : ", all(num))       #True
print("All : ", all([1,0,2]))   #False

print("Any : ", any(num))       #True
print("Any : ", any([1,0,2]))   #True
print("Any : ", any([0,0,0]))   #False

#count()- count the occurance of a number
#index()- returns the index of first ocuurance

num1 = [1,2,4,3,4,2,5,4]
print("Count of 4 : ", num1.count(4))  #3
print("index of 4 : ",num1.index(4))   #2

#in - check if value exists in a sequence
print(4 in num1)    #True
print(10 in num1)   #False

#check if 2 lists are identical (==)
list1 = [1,2,3]
list2 = [1,2,3] 
print(list1 == list2)   #True
print(list1 is list2)   #False (is compare the reference or address in memory)

#Add items
list9 = [1,2,3]
list9.append(8)     #insert at end 
print(list9)        #[1, 2, 3, 8]
list9.insert(0,5)   #insert(index,value)
print(list9)        #[5, 1, 2, 3, 8]

#Removing items
list9.clear()
print("All clear : ",list9)     #[]
list9 = [1,2,3]

list9.remove(2)
print(list9)        #[1,3]
removed_item = list9.pop()         #if no index provided it removes last item 
print("list is ", list9, "removed item is : ",removed_item)     #list is  [1] removed item is :  3

#Update items
list9[0]=7
print(list9)    #7

#Sort list
list5 = ['c','b','a']

list5.sort()
print(list5)    #['a', 'b', 'c']
list5.sort(reverse=True)
print(list5)    #['c', 'b', 'a']

new_list = sorted(list5)
print(new_list)     #new list created - ['a', 'b', 'c']
new_list_desc = sorted(list5, reverse=True)
print(new_list_desc)    #['c', 'b', 'a']

#Reverse the list
list6 = [1,4,7,2]
print("original list", list6)
list6.reverse()
print("reversed list", list6)

new_list = reversed(list6)
print("new reversed list", list(new_list))

# #ordered
# #Duplicates
# #Indexed
# #Mutable - can be modified
# print("-----------------------------------------------------------------------------------------")
# print("Lists : ordered, Allow Duplicates, Indexed, Mutable as well")
# my_list = [10,30,20,50,40,10]
# print(my_list)
# print(my_list[2])
# my_list[3]=80
# print(my_list)

# print("-----------------------------------------------------------------------------------------")
# # Tuple - Order collection that cannot be modified
# #Use case : where we want data to be protected ex DB credentials.
# print("Tuple : ordered, Allow Duplicates, Indexed, --> X not mutable")
# my_tuple = (10,30,20,50,40,10)
# print(my_tuple)
# print(my_tuple[2])
# # my_tuple[3]=80      #TypeError: 'tuple' object does not support item assignment
# # print(my_tuple)

# print("-----------------------------------------------------------------------------------------")
# # Set - Unordered collection of Unique values
# print("Set : X Unordered, Does notAllow Duplicates, Not Indexed , mutable")
# my_set = {10,30,20,50,40,10}
# print(my_set)       #{50, 20, 40, 10, 30} - unordered, duplicates not allowed
# my_set.remove(20)
# print(my_set)           #mutable - {50, 40, 10, 30}
# # print(my_set[2])    #TypeError: 'set' object is not subscriptable

# my_set.add(90)      #add new value
# print(my_set)
# my_set.update([1,2,3])      #It accepts an iterable value - can be set, list, tuple or string
# print(my_set)
# my_set |= {3,4}     #alternate for update
# print(my_set)

# #remove() vs discard() -> if value is present remove and discard both will remove it, but if value not presnet remove will give error and discard will not give any error.
# my_set.remove(90)
# my_set.discard(90)
# print(my_set)

# #Set math operations
# a = {10,20,30,40}
# b = {30,40,50,60}

# #Combination of both sets - union() or |
# print(a.union(b))   #{40, 10, 50, 20, 60, 30
# print(a | b)        #{40, 10, 50, 20, 60, 30

# #Common in both sets - intersection() or &
# print(a.intersection(b))    #{40, 30}
# print(a & b)                #{40, 30}

# #Present in A but not in B - difference() or -
# print(a.difference(b))      #{10, 20}
# print(a - b)                #{10, 20}

# #Find none shared values - symmetric_difference or ^
# print(a.symmetric_difference(b))    #{10, 50, 20, 60}
# print(a ^ b)                        #{10, 50, 20, 60}

# #If all items from A exists in B - issubset() or issuperset()
# print(a.issubset(b))
# print(a.issuperset(b))
# # check if both sets share no items - isdisjoint()
# print(a.isdisjoint(b))

# print("-----------------------------------------------------------------------------------------")
# #dictionaries - store values in the form of key value pair
# print("dictionaries : ordered, Does not Allow Duplicates keys, duplicate values allowed, Indexed using keys , mutable")

# my_dict = {'a':10, 'b':20, 'c':30}
# print(my_dict)          #orderered : {'a': 10, 'b': 20, 'c': 30}
# print(my_dict['b'])     #indexed(key)
# my_dict['b']=80
# print(my_dict)          #{'a': 10, 'b': 80, 'c': 30}

# print(my_dict.get('z', "Undefined key"))    #get() - returns none or default value

# #check if key present in dictionary
# print('a' in my_dict)   #True
# print('z' in my_dict)   #False

# #To get all keys - .keys(), all values - .values(), both key value - .item()
# print(my_dict.keys())   #dict_keys(['a', 'b', 'c'])
# print(my_dict.values()) #dict_values([10, 80, 30])
# print(my_dict.items())  #dict_items([('a', 10), ('b', 80), ('c', 30)]) -> it returns a list of tuple

# #iterate through dictionary
# for key,value in my_dict.items():
#     print(key, value)

# #Add, remove, update
# my_dict['d']=100
# print(my_dict)      #Add : {'a': 10, 'b': 80, 'c': 30, 'd': 100}
# my_dict['b']=30
# print(my_dict)      #Update : {'a': 10, 'b': 30, 'c': 30, 'd': 100}
# my_dict.update({"a":15,'b':25}) #update multiple values
# print(my_dict)      #{'a': 15, 'b': 25, 'c': 30, 'd': 100}

# #pop() - removes the key and returns the value, or returns default if the key is missing
# del_value = my_dict.pop('d')
# print(del_value)    #100
# del_value = my_dict.pop('z', "Undefined key for removal")
# print(del_value)    #Undefined key for removal

# my_dict.popitem()   #removes the last item
# print(my_dict)      #{'a': 15, 'b': 25}

# #create a new dictionary with default values - fromkeys(<list of keys>, value)
# # user = my_dict.fromkeys((["id,"name","age"],3))
