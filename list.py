# list
# 🔹 Create List
lst = [1, 2, 3, 4, 5]
print("Original List:", lst)

# 🔹 Accessing Elements
print("First:", lst[0])
print("Last:", lst[-1])

# 🔹 Slicing
print("Slicing (1:4):", lst[1:4])

# 🔹 Modify List
lst[0] = 10
print("After Modification:", lst)

# 🔹 Add Elements
lst.append(6)
print("After Append:", lst)

lst.insert(1, 99)
print("After Insert:", lst)

lst.extend([7, 8])
print("After Extend:", lst)

# 🔹 Remove Elements
lst.remove(99)
print("After Remove:", lst)

lst.pop()
print("After Pop:", lst)

del lst[0]
print("After Delete:", lst)

# 🔹 List Operations
l1 = [1, 2]
l2 = [3, 4]

print("Concatenation:", l1 + l2)
print("Repetition:", l1 * 2)

# 🔹 Membership
print("Is 3 in list?", 3 in lst)

# 🔹 Length
print("Length:", len(lst))

# 🔹 Built-in Functions
nums = [4, 2, 8, 1]
print("Max:", max(nums))
print("Min:", min(nums))
print("Sum:", sum(nums))

# 🔹 Sorting
nums.sort()
print("Sorted:", nums)

nums.sort(reverse=True)
print("Descending:", nums)

# 🔹 Reverse
nums.reverse()
print("Reversed:", nums)

# 🔹 Copy List
copy_lst = nums.copy()
print("Copied List:", copy_lst)

# 🔹 Count & Index
nums2 = [1, 2, 2, 3]
print("Count of 2:", nums2.count(2))
print("Index of 3:", nums2.index(3))

# 🔹 Looping
print("Looping:")
for i in lst:
    print(i, end=" ")
print()

# 🔹 List Comprehension
squares = [x*x for x in range(5)]
print("List Comprehension:", squares)

# 🔹 Nested List
nested = [[1, 2], [3, 4]]
print("Nested Access:", nested[1][0])

# 🔹 List as Stack
stack = []
stack.append(1)
stack.append(2)
stack.pop()
print("Stack:", stack)

# 🔹 List as Queue
queue = []
queue.append(1)
queue.append(2)
queue.pop(0)
print("Queue:", queue)

# 🔹 Packing & Unpacking
a, b, c = [10, 20, 30]
print("Unpacked:", a, b, c)

# 🔹 Functions with List
def add_all(numbers):
    return sum(numbers)

print("Function result:", add_all([1, 2, 3]))

# 🔹 Conversion
tup = (1, 2, 3)
print("Tuple to List:", list(tup))

string = "hello"
print("String to List:", list(string))

# 🔹 Clear List
lst.clear()
print("After Clear:", lst)