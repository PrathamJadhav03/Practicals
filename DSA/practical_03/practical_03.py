"""
DSA Practical 03: Circular Singly Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularSinglyLinkedList:
    def __init__(self):
        self.head = None

    def add_to_beginning(self, data):
        """Insert a node at the start while preserving circular linkage."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        last_node = self.head
        while last_node.next != self.head:
            last_node = last_node.next
        new_node.next = self.head
        last_node.next = new_node
        self.head = new_node

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        last_node = self.head
        while last_node.next != self.head:
            last_node = last_node.next
        last_node.next = new_node
        new_node.next = self.head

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
        """Delete the first node matching key while preserving circularity."""
        if not self.head:
            print("Circular list is empty. Nothing to delete.")
            return

        current_node = self.head
        if current_node.data == key:
            if current_node.next == self.head:
                self.head = None
                return
            last_node = self.head
            while last_node.next != self.head:
                last_node = last_node.next
            last_node.next = self.head.next
            self.head = self.head.next
            return

        prev_node = current_node
        current_node = current_node.next
        while current_node != self.head:
            if current_node.data == key:
                prev_node.next = current_node.next
                return
            prev_node = current_node
            current_node = current_node.next

        print(f"Key {key} not found in the circular list.")

    def display(self):
        if not self.head:
            print("None")
            return
        current_node = self.head
        while True:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
            if current_node == self.head:
                break
        print("(back to head)")


if __name__ == "__main__":
    circular_linked_list = CircularSinglyLinkedList()
    circular_linked_list.append(1)
    circular_linked_list.append(2)
    circular_linked_list.append(3)
    circular_linked_list.add_to_beginning(0)

    print("Circular Singly Linked List:")
    circular_linked_list.display()

    pos = circular_linked_list.search(2)
    print(f"Search 2: {'Found at index ' + str(pos) if pos != -1 else 'Not found'}")

    circular_linked_list.delete(0)
    print("After deleting head (0):")
    circular_linked_list.display()

    circular_linked_list.delete(2)
    print("After deleting 2:")
    circular_linked_list.display()

    circular_linked_list.delete(99)
