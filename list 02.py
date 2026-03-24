#advanc level list
# 🔹 Advanced List Operations in One Program

# 1. List Comprehension
lst = [x for x in range(10)]
print("List:", lst)

squares = [x*x for x in lst]
print("Squares:", squares)

even = [x for x in lst if x % 2 == 0]
print("Even numbers:", even)

# 2. Nested List Comprehension
matrix = [[i*j for j in range(3)] for i in range(3)]
print("Matrix:", matrix)

# 3. Flatten Nested List
nested = [[1, 2], [3, 4], [5, 6]]
flat = [item for sublist in nested for item in sublist]
print("Flattened:", flat)

# 4. Lambda with map()
nums = [1, 2, 3, 4]
double = list(map(lambda x: x*2, nums))
print("Doubled:", double)

# 5. filter()
even_nums = list(filter(lambda x: x % 2 == 0, nums))
print("Filtered evens:", even_nums)

# 6. reduce()
from functools import reduce
sum_all = reduce(lambda x, y: x + y, nums)
print("Reduced sum:", sum_all)

# 7. zip()
names = ["A", "B", "C"]
marks = [90, 80, 70]
zipped = list(zip(names, marks))
print("Zipped:", zipped)

# 8. enumerate()
for index, value in enumerate(nums):
    print(index, value)

# 9. Sorting (Advanced)
data = [(1, 3), (2, 1), (4, 2)]
sorted_data = sorted(data, key=lambda x: x[1])
print("Sorted by second value:", sorted_data)

# 10. Custom Sorting (Descending)
sorted_desc = sorted(nums, reverse=True)
print("Descending:", sorted_desc)

# 11. Copying Lists
import copy
original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 99
print("Shallow Copy:", shallow)
print("Deep Copy:", deep)

# 12. List as Stack
stack = []
stack.append(10)
stack.append(20)
stack.pop()
print("Stack:", stack)

# 13. List as Queue
queue = []
queue.append(10)
queue.append(20)
queue.pop(0)
print("Queue:", queue)

# 14. Unpacking with *
a, *b = [1, 2, 3, 4]
print("Unpacking:", a, b)

# 15. Merge Lists
l1 = [1, 2]
l2 = [3, 4]
merged = [*l1, *l2]
print("Merged:", merged)

# 16. Remove Duplicates
dup = [1, 2, 2, 3, 3, 4]
unique = list(set(dup))
print("Unique:", unique)

# 17. Frequency Count
freq = {x: dup.count(x) for x in dup}
print("Frequency:", freq)

# 18. Rotate List
lst2 = [1, 2, 3, 4, 5]
k = 2
rotated = lst2[k:] + lst2[:k]
print("Rotated:", rotated)

# 19. Find Max/Min with index
nums = [10, 50, 20, 5]
max_val = max(nums)
print("Max value:", max_val, "Index:", nums.index(max_val))

# 20. All / Any
print("All > 0:", all(x > 0 for x in nums))
print("Any > 40:", any(x > 40 for x in nums))

# 21. List to String
chars = ['H', 'e', 'l', 'l', 'o']
string = ''.join(chars)
print("String:", string)

# 22. String to List
s = "Python"
print("List:", list(s))

# 23. Transpose Matrix
matrix = [[1, 2, 3], [4, 5, 6]]
transpose = list(map(list, zip(*matrix)))
print("Transpose:", transpose)

# 24. Chunk List
lst3 = [1, 2, 3, 4, 5, 6]
chunks = [lst3[i:i+2] for i in range(0, len(lst3), 2)]
print("Chunks:", chunks)

# 25. Remove Elements Conditionally
lst4 = [1, 2, 3, 4, 5]
lst4 = [x for x in lst4 if x % 2 != 0]
print("Removed evens:", lst4)