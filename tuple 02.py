#advanced level tupple 
# 🔹 Create Tuple
t = (1, 2, 3, 4, 5)
print("Original Tuple:", t)

# 🔹 Accessing
print("First element:", t[0])
print("Last element:", t[-1])

# 🔹 Slicing
print("Slicing (1:4):", t[1:4])

# 🔹 Concatenation
t2 = (6, 7)
print("Concatenation:", t + t2)

# 🔹 Repetition
print("Repetition:", t2 * 2)

# 🔹 Membership
print("Is 3 in tuple?", 3 in t)

# 🔹 Length
print("Length:", len(t))

# 🔹 Built-in functions
print("Max:", max(t))
print("Min:", min(t))
print("Sum:", sum(t))

# 🔹 Tuple Methods
t3 = (1, 2, 2, 3)
print("Count of 2:", t3.count(2))
print("Index of 3:", t3.index(3))

# 🔹 Looping
print("Looping:")
for i in t:
    print(i, end=" ")
print()

# 🔹 Packing & Unpacking
packed = 10, 20, 30
a, b, c = packed
print("Unpacked values:", a, b, c)

# 🔹 Extended Unpacking
a, *b = (1, 2, 3, 4)
print("Extended unpacking:", a, b)

# 🔹 Function returning tuple
def calc(x, y):
    return x + y, x - y

res1, res2 = calc(10, 5)
print("Function return:", res1, res2)

# 🔹 Tuple as function argument
def add(*nums):
    return sum(nums)

print("Function argument:", add(1, 2, 3, 4))

# 🔹 Nested Tuple
nested = (1, (2, 3), (4, 5))
print("Nested access:", nested[1][1])

# 🔹 Tuple comprehension (using generator)
gen_tuple = tuple(x*x for x in range(5))
print("Generator tuple:", gen_tuple)

# 🔹 Sorting
unsorted_t = (4, 1, 3, 2)
sorted_t = tuple(sorted(unsorted_t))
print("Sorted tuple:", sorted_t)

# 🔹 Comparison
t1 = (1, 2, 3)
t2 = (1, 2, 4)
print("Comparison t1 < t2:", t1 < t2)

# 🔹 Tuple as dictionary key
d = {(1, 2): "A", (3, 4): "B"}
print("Dictionary with tuple key:", d[(1, 2)])

# 🔹 zip() with tuple
a = (1, 2, 3)
b = ('a', 'b', 'c')
zipped = tuple(zip(a, b))
print("Zipped tuple:", zipped)

# 🔹 Tuple unpacking in loop
pairs = [(1, 2), (3, 4), (5, 6)]
print("Unpacking in loop:")
for x, y in pairs:
    print(x, y)

# 🔹 Immutability test
t4 = (1, [2, 3])
t4[1][0] = 99
print("Mutable inside tuple:", t4)

# 🔹 Conversion
lst = [1, 2, 3]
tup = tuple(lst)
print("List to Tuple:", tup)

lst2 = list(tup)
print("Tuple to List:", lst2)
