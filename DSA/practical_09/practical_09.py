"""
DSA Practical 09: Reverse a Singly Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def reverse_iterative(self):
        """Reverse the linked list in-place using three pointers."""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def reverse_recursive(self):
        """Reverse the linked list recursively."""
        def _reverse(node):
            if node is None or node.next is None:
                return node
            new_head = _reverse(node.next)
            node.next.next = node
            node.next = None
            return new_head

        self.head = _reverse(self.head)

    def display(self):
        if not self.head:
            print("None")
            return
        current = self.head
        parts = []
        while current:
            parts.append(str(current.data))
            current = current.next
        print(" -> ".join(parts) + " -> None")


def main():
    linked_list = SinglyLinkedList()
    raw = input("Enter elements separated by spaces [10 20 30 40 50]: ").strip()
    elements = raw.split() if raw else ["10", "20", "30", "40", "50"]

    for item in elements:
        linked_list.append(item)

    print("\nOriginal Singly Linked List:")
    linked_list.display()

    linked_list.reverse_iterative()
    print("\nReversed Singly Linked List (Iterative):")
    linked_list.display()

    linked_list.reverse_recursive()
    print("\nReversed Back Again (Recursive):")
    linked_list.display()


if __name__ == "__main__":
    main()
