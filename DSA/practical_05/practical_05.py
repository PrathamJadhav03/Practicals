"""
DSA Practical 05: Stack using Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        """Push an item onto the top of the stack."""
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        """Remove and return the top item of the stack."""
        if self.is_empty():
            raise IndexError("Stack Underflow: Cannot pop from an empty stack.")
        popped_data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_data

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Stack is empty.")
        return self.top.data

    def display(self):
        if self.is_empty():
            print("Stack is empty.")
            return
        current_node = self.top
        while current_node:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")


if __name__ == "__main__":
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    print("Stack:")
    stack.display()
    print(f"Top element (peek): {stack.peek()} | Size: {stack.size}")

    print(f"Popped: {stack.pop()}")
    print(f"Popped: {stack.pop()}")
    print("Stack after two pops:")
    stack.display()

    print(f"Popped: {stack.pop()}")
    try:
        stack.pop()
    except IndexError as e:
        print(e)
