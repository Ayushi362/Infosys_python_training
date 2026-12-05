#dict all operation
my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(my_dict["name"])  # Output: Alice
print(my_dict["age"])   # Output: 30
print(my_dict["city"])  # Output: New York

#remove an item from the dictionary 
del my_dict["age"]
print(my_dict)  # Output: {'name': 'Alice', 'city': 'New York'}

#update
my_dict["age"] = 31
print(my_dict)  # Output: {'name': 'Alice', 'city': 'New York', 'age': 31}

#add
my_dict["country"] = "USA"
print(my_dict)  # Output: {'name': 'Alice', 'city': 'New York', 'age': 31, 'country': 'USA'}

#get
print(my_dict.get("name"))  # Output: Alice


#object
print(my_dict)  # Output: {'name': 'Alice', 'city': 'New York', 'age': 31, 'country': 'USA'}

#length
print(len(my_dict))  # Output: 4


#return all thre values of the dictionary
print(my_dict.values())  # Output: dict_values(['Alice', 'New York', 31, 'USA'])

#return all the keys of the dictionary
print(my_dict.keys())  # Output: dict_keys(['name', 'city', 'age', 'country'])
#return all the items of the dictionary
print(my_dict.items())  # Output: dict_items([('name', 'Alice'), ('city', 'New York'), ('age', 31), ('country', 'USA')]) 




#dict to list
my_list = list(my_dict.items())
print(my_list)  # Output: [('name', 'Alice'), ('city', 'New York'), ('age', 31), ('country', 'USA')]

#dict to tuple
my_tuple = tuple(my_dict.items()) 
print(my_tuple)  # Output: (('name', 'Alice'), ('city', 'New York'), ('age', 31), ('country', 'USA'))

#clear
my_dict.clear()

#write a program to create a dict where each word in th above string is a key and the number of occurences of the word is the value of the key
str=" a future contract is a derivative but the future exchange doesn't call them derivatives they call them furures"
freq={}
list = str.split()
for l in list:
     if l in freq:
          freq[l]+=1
     else:
          freq[l]=1

print(freq)




#list
