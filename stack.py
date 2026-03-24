# stck operations
stack = []

# Push
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after push:", stack)

# Pop
stack.pop()
print("After pop:", stack)

# Peek (top element)
print("Top element:", stack[-1])

# Check empty
print("Is empty?", len(stack) == 0)

# using class 
class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return "Underflow"

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return "Empty"

    def is_empty(self):
        return len(self.stack) == 0

    def display(self):
        print(self.stack)

# Usage
s = Stack()
s.push(10)
s.push(20)
s.push(30)

s.display()
print("Popped:", s.pop())
print("Top:", s.peek())