# Let's start with a fresh list
shivam_list = [10, 20, 30, 40]

# 1. append() – Add an item to the end
shivam_list.append(50)
print("After append:", shivam_list)

# 2. extend() – Add multiple items
shivam_list.extend([60, 70])
print("After extend:", shivam_list)

# 3. insert() – Insert at a specific index
shivam_list.insert(2, 25)
print("After insert at index 2:", shivam_list)

# 4. remove() – Remove first occurrence of a value
shivam_list.remove(30)
print("After removing 30:", shivam_list)

# 5. pop() – Remove and return last item (or by index)
last_item = shivam_list.pop()
print("Popped item:", last_item)
print("After pop:", shivam_list)

# 6. clear() – Remove all items
temp_list = shivam_list.copy()
temp_list.clear()
print("After clear:", temp_list)

# 7. index() – Find index of a value
index_25 = shivam_list.index(25)
print("Index of 25:", index_25)

# 8. count() – Count occurrences
shivam_list.append(20)
print("Count of 20:", shivam_list.count(20))

# 9. sort() – Sort the list
shivam_list.sort()
print("After sort:", shivam_list)

# 10. reverse() – Reverse the list
shivam_list.reverse()
print("After reverse:", shivam_list)

# 11. copy() – Make a shallow copy
copied_list = shivam_list.copy()
print("Copied list:", copied_list)