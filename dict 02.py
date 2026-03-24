# advanced level dictionary
# 🔹 Advanced Python Dictionary Operations - All in One

# 1. Create Dictionary
my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("Original Dictionary:", my_dict)

# 2. Access Values
print("Access name:", my_dict["name"])
print("Access age using get():", my_dict.get("age"))

# 3. Modify & Add Values
my_dict["age"] += 1          # Modify
my_dict["email"] = "alice@example.com"  # Add new key
print("After modify & add:", my_dict)

# 4. Remove Elements
removed = my_dict.pop("city")
print("Removed city:", removed)
last_item = my_dict.popitem()
print("Removed last item:", last_item)
print("Dictionary now:", my_dict)

# 5. Check Key Existence
print("Has 'name'? ", "name" in my_dict)
print("Has 'salary'? ", "salary" not in my_dict)

# 6. Keys, Values, Items
print("Keys:", list(my_dict.keys()))
print("Values:", list(my_dict.values()))
print("Items:", list(my_dict.items()))

# 7. Looping Through Dictionary
for k, v in my_dict.items():
    print(f"{k} → {v}")

# 8. Copying Dictionary
copy_dict = my_dict.copy()
print("Copied dictionary:", copy_dict)

# 9. Merge Dictionaries (Update)
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict1.update(dict2)
print("After merging dict2 into dict1:", dict1)

# 10. Nested Dictionary
students = {
    "101": {"name": "Alice", "marks": 90},
    "102": {"name": "Bob", "marks": 85}
}
print("Nested dictionary:", students)
print("Alice's marks:", students["101"]["marks"])

# 11. Iterate Nested Dictionary
for roll, info in students.items():
    print(f"Roll: {roll}, Name: {info['name']}, Marks: {info['marks']}")

# 12. Dictionary Comprehension
squares = {x: x**2 for x in range(5)}
print("Squares dict:", squares)

# 13. Filter Dictionary (values > 2)
filtered = {k: v for k, v in squares.items() if v > 2}
print("Filtered dict (v>2):", filtered)

# 14. Sort Dictionary by Key
sorted_by_key = dict(sorted(squares.items()))
print("Sorted by key:", sorted_by_key)

# 15. Sort Dictionary by Value
sorted_by_val = dict(sorted(squares.items(), key=lambda item: item[1]))
print("Sorted by value:", sorted_by_val)

# 16. Get Value with Default
val = my_dict.get("salary", "Not Found")
print("Get salary with default:", val)

# 17. Frequency Count from List into Dict
nums = [1, 2, 2, 3, 3, 3]
freq = {x: nums.count(x) for x in set(nums)}
print("Frequency count:", freq)

# 18. Dictionary from Lists
keys = ["x", "y", "z"]
values = [10, 20, 30]
dict_from_lists = dict(zip(keys, values))
print("Dictionary from lists:", dict_from_lists)

# 19. Merge Two Dictionaries (Python 3.9+ style)
dict_a = {"m": 1, "n": 2}
dict_b = {"n": 3, "o": 4}
merged_dict = dict_a | dict_b
print("Merged dict (Python 3.9+):", merged_dict)

# 20. Nested Dictionary Update
students["101"]["marks"] += 5
print("Updated Alice's marks:", students)

# 21. Clear Dictionary
copy_dict.clear()
print("After clearing copy_dict:", copy_dict)

# 22. Delete Entire Dictionary
del dict_from_lists
# print(dict_from_lists)  # ❌ Would give error