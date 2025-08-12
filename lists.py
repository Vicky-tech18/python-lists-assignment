# empty list
my_list = []
print(my_list)

# adding values to an empty list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# inserting a value to the second position in the list
my_list.insert(1, 15)
print(my_list)

# extending the list
my_list.extend([50, 60, 70])
print(my_list)

# removing the last eement from the list
my_list.remove(70)
print(my_list)

# sorting the element
my_list.sort()
print(my_list)

#finding and printing the index of the value 30
index_of_30 = my_list.index(30)
print("list", my_list)
print("index of 30:", index_of_30)