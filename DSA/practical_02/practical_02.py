"""
DSA Practical 02: Doubly Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def add_to_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node

    def append(self, data):
        """Append a node at the end of the doubly linked list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node
        new_node.prev = last_node

    def add_after_node(self, prev_node_data, data):
        current_node = self.head
        while current_node and current_node.data != prev_node_data:
            current_node = current_node.next
        if not current_node:
            print(f"Node with data {prev_node_data} not found.")
            return
        new_node = Node(data)
        new_node.next = current_node.next
        new_node.prev = current_node
        if current_node.next:
            current_node.next.prev = new_node
        current_node.next = new_node

    def search(self, key):
        """Return 0-based index if key is found, else -1."""
        current_node = self.head
        index = 0
        while current_node:
            if current_node.data == key:
                return index
            current_node = current_node.next
            index += 1
        return -1

    def delete(self, key):
        """Delete the first node matching key."""
        if not self.head:
            print("List is empty. Nothing to delete.")
            return
        current_node = self.head
        while current_node and current_node.data != key:
            current_node = current_node.next
        if not current_node:
            print(f"Key {key} not found in the list.")
            return

        if current_node.prev:
            current_node.prev.next = current_node.next
        else:
            self.head = current_node.next

        if current_node.next:
            current_node.next.prev = current_node.prev

    def display_forward(self):
        current_node = self.head
        while current_node:
            print(current_node.data, end=" <-> ")
            current_node = current_node.next
        print("None")

    def display_backward(self):
        current_node = self.head
        if not current_node:
            print("None")
            return
        while current_node.next:
            current_node = current_node.next
        while current_node:
            print(current_node.data, end=" <-> ")
            current_node = current_node.prev
        print("None")


if __name__ == "__main__":
    doubly_linked_list = DoublyLinkedList()
    doubly_linked_list.add_to_beginning(1)
    doubly_linked_list.add_to_beginning(0)
    doubly_linked_list.add_after_node(1, 2)
    doubly_linked_list.append(3)

    print("Doubly Linked List (Forward):")
    doubly_linked_list.display_forward()
    print("Doubly Linked List (Backward):")
    doubly_linked_list.display_backward()

    pos = doubly_linked_list.search(2)
    print(f"Search 2: {'Found at index ' + str(pos) if pos != -1 else 'Not found'}")

    doubly_linked_list.delete(1)
    print("After deleting 1 (Forward):")
    doubly_linked_list.display_forward()
    doubly_linked_list.delete(99)
