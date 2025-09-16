# Create a list
my_list = []
elements_to_add = [10,20,30,40]
for elements in elements_to_add:
   my_list.append(elements)
print(my_list)

# Insert element
my_list.insert(1,15)
print(my_list)


# Merging two List
new_list = [50,60,70]
my_list.extend(new_list)
print(my_list)

# Delete the element
my_list.pop()
print(my_list)

# Sorting the list
my_list.sort()
print(my_list)


# Finding the index of element
element_to_find = 30
index = my_list.index(element_to_find)
print(f"The index of '{element_to_find}' is: {index}")

