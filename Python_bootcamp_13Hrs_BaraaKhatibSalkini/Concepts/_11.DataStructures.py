#ordered
#Duplicates
#Indexed
#Mutable - can be modified
print("-----------------------------------------------------------------------------------------")
print("Lists : ordered, Allow Duplicates, Indexed, Mutable as well")
my_list = [10,30,20,50,40,10]
print(my_list)
print(my_list[2])
my_list[3]=80
print(my_list)

print("-----------------------------------------------------------------------------------------")
# Tuple - Order collection that cannot be modified
#Use case : where we want data to be protected ex DB credentials.
print("Tuple : ordered, Allow Duplicates, Indexed, --> X not mutable")
my_tuple = (10,30,20,50,40,10)
print(my_tuple)
print(my_tuple[2])
# my_tuple[3]=80      #TypeError: 'tuple' object does not support item assignment
# print(my_tuple)

print("-----------------------------------------------------------------------------------------")
# Set - Unordered collection of Unique values
print("Set : X Unordered, Does notAllow Duplicates, Not Indexed , mutable")
my_set = {10,30,20,50,40,10}
print(my_set)       #{50, 20, 40, 10, 30} - unordered, duplicates not allowed
my_set.remove(20)
print(my_set)           #mutable - {50, 40, 10, 30}
# print(my_set[2])    #TypeError: 'set' object is not subscriptable

my_set.add(90)      #add new value
print(my_set)
my_set.update([1,2,3])      #It accepts an iterable value - can be set, list, tuple or string
print(my_set)
my_set |= {3,4}     #alternate for update
print(my_set)

#remove() vs discard() -> if value is present remove and discard both will remove it, but if value not presnet remove will give error and discard will not give any error.
my_set.remove(90)
my_set.discard(90)
print(my_set)

#Set math operations
a = {10,20,30,40}
b = {30,40,50,60}

#Combination of both sets - union() or |
print(a.union(b))   #{40, 10, 50, 20, 60, 30
print(a | b)        #{40, 10, 50, 20, 60, 30

#Common in both sets - intersection() or &
print(a.intersection(b))    #{40, 30}
print(a & b)                #{40, 30}

#Present in A but not in B - difference() or -
print(a.difference(b))      #{10, 20}
print(a - b)                #{10, 20}

#Find none shared values - symmetric_difference or ^
print(a.symmetric_difference(b))    #{10, 50, 20, 60}
print(a ^ b)                        #{10, 50, 20, 60}

#If all items from A exists in B - issubset() or issuperset()
print(a.issubset(b))
print(a.issuperset(b))
# check if both sets share no items - isdisjoint()
print(a.isdisjoint(b))

print("-----------------------------------------------------------------------------------------")
#dictionaries - store values in the form of key value pair
print("dictionaries : ordered, Does not Allow Duplicates keys, duplicate values allowed, Indexed using keys , mutable")

my_dict = {'a':10, 'b':20, 'c':30}
print(my_dict)          #orderered : {'a': 10, 'b': 20, 'c': 30}
print(my_dict['b'])     #indexed(key)
my_dict['b']=80
print(my_dict)          #{'a': 10, 'b': 80, 'c': 30}

print(my_dict.get('z', "Undefined key"))    #get() - returns none or default value

#check if key present in dictionary
print('a' in my_dict)   #True
print('z' in my_dict)   #False

#To get all keys - .keys(), all values - .values(), both key value - .item()
print(my_dict.keys())   #dict_keys(['a', 'b', 'c'])
print(my_dict.values()) #dict_values([10, 80, 30])
print(my_dict.items())  #dict_items([('a', 10), ('b', 80), ('c', 30)]) -> it returns a list of tuple

#iterate through dictionary
for key,value in my_dict.items():
    print(key, value)

#Add, remove, update
my_dict['d']=100
print(my_dict)      #Add : {'a': 10, 'b': 80, 'c': 30, 'd': 100}
my_dict['b']=30
print(my_dict)      #Update : {'a': 10, 'b': 30, 'c': 30, 'd': 100}
my_dict.update({"a":15,'b':25}) #update multiple values
print(my_dict)      #{'a': 15, 'b': 25, 'c': 30, 'd': 100}

#pop() - removes the key and returns the value, or returns default if the key is missing
del_value = my_dict.pop('d')
print(del_value)    #100
del_value = my_dict.pop('z', "Undefined key for removal")
print(del_value)    #Undefined key for removal

my_dict.popitem()   #removes the last item
print(my_dict)      #{'a': 15, 'b': 25}

#create a new dictionary with default values - fromkeys(<list of keys>, value)
# user = my_dict.fromkeys((["id,"name","age"],3))
