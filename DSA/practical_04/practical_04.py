"""
DSA Practical 04: Circular Doubly Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    def add_to_beginning(self, data):
        """Insert a node at the start in O(1) time."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return
        last_node = self.head.prev
        new_node.next = self.head
        new_node.prev = last_node
        last_node.next = new_node
        self.head.prev = new_node
        self.head = new_node

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return
        last_node = self.head.prev
        last_node.next = new_node
        new_node.prev = last_node
        new_node.next = self.head
        self.head.prev = new_node

    def search(self, key):
        """Return 0-based index if key is found, else -1."""
        if not self.head:
            return -1
        current_node = self.head
        index = 0
        while True:
            if current_node.data == key:
                return index
            current_node = current_node.next
            index += 1
            if current_node == self.head:
                break
        return -1

    def delete(self, key):
        """Delete the first node matching key while preserving circular links."""
        if not self.head:
            print("Circular doubly list is empty. Nothing to delete.")
            return

        current_node = self.head
        while True:
            if current_node.data == key:
                if current_node.next == current_node:
                    self.head = None
                    return
                current_node.prev.next = current_node.next
                current_node.next.prev = current_node.prev
                if current_node == self.head:
                    self.head = current_node.next
                return
            current_node = current_node.next
            if current_node == self.head:
                break

        print(f"Key {key} not found in the circular doubly list.")

    def display_forward(self):
        if not self.head:
            print("None")
            return
        current_node = self.head
        while True:
            print(current_node.data, end=" <-> ")
            current_node = current_node.next
            if current_node == self.head:
                break
        print("(back to head)")

    def display_backward(self):
        if not self.head:
            print("None")
            return
        current_node = self.head.prev
        while True:
            print(current_node.data, end=" <-> ")
            current_node = current_node.prev
            if current_node == self.head.prev:
                break
        print("(back to head)")


if __name__ == "__main__":
    circular_doubly_linked_list = CircularDoublyLinkedList()
    circular_doubly_linked_list.append(1)
    circular_doubly_linked_list.append(2)
    circular_doubly_linked_list.append(3)
    circular_doubly_linked_list.add_to_beginning(0)

    print("Circular Doubly Linked List (Forward):")
    circular_doubly_linked_list.display_forward()
    print("Circular Doubly Linked List (Backward):")
    circular_doubly_linked_list.display_backward()

    pos = circular_doubly_linked_list.search(2)
    print(f"Search 2: {'Found at index ' + str(pos) if pos != -1 else 'Not found'}")

    circular_doubly_linked_list.delete(0)
    print("After deleting head (0) (Forward):")
    circular_doubly_linked_list.display_forward()

    circular_doubly_linked_list.delete(2)
    print("After deleting 2 (Backward):")
    circular_doubly_linked_list.display_backward()

    circular_doubly_linked_list.delete(99)
