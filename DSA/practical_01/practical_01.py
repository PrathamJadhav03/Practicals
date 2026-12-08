"""
DSA Practical 01: Singly Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def add_to_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        """Add a node to the end of the linked list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current_node = self.head
        while current_node.next:
            current_node = current_node.next
        current_node.next = new_node

    def add_after_node(self, prev_node_data, data):
        current_node = self.head
        while current_node and current_node.data != prev_node_data:
            current_node = current_node.next
        if not current_node:
            print(f"Node with data {prev_node_data} not found.")
            return
        new_node = Node(data)
        new_node.next = current_node.next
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

    def display(self):
        current_node = self.head
        while current_node:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")

    def delete(self, key):
        if not self.head:
            print("List is empty. Nothing to delete.")
            return
        current_node = self.head
        if current_node.data == key:
            self.head = current_node.next
            return
        prev_node = None
        while current_node and current_node.data != key:
            prev_node = current_node
            current_node = current_node.next
        if not current_node:
            print(f"Key {key} not found in the list.")
            return
        prev_node.next = current_node.next


if __name__ == "__main__":
    linked_list = SinglyLinkedList()
    linked_list.add_to_beginning(1)
    linked_list.add_to_beginning(2)
    linked_list.add_to_beginning(3)
    linked_list.append(5)
    linked_list.add_after_node(2, 4)

    print("Singly Linked List:")
    linked_list.display()

    pos = linked_list.search(4)
    print(f"Search 4: {'Found at index ' + str(pos) if pos != -1 else 'Not found'}")

    linked_list.delete(2)
    print("Singly Linked List after deleting 2:")
    linked_list.display()

    linked_list.delete(99)
    