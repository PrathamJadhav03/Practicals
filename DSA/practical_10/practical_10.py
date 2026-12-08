"""
DSA Practical 10: Sort a Singly Linked List (Merge Sort on Nodes)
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

    def _split_middle(self, head):
        """Split the linked list into two halves using slow/fast pointers."""
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow.next
        slow.next = None
        return head, middle

    def _merge(self, left, right, ascending=True):
        """Merge two sorted linked lists in-place."""
        dummy = Node(0)
        tail = dummy

        while left and right:
            take_left = (left.data <= right.data) if ascending else (left.data >= right.data)
            if take_left:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        tail.next = left if left else right
        return dummy.next

    def _merge_sort(self, head, ascending=True):
        if head is None or head.next is None:
            return head
        left_half, right_half = self._split_middle(head)
        left_sorted = self._merge_sort(left_half, ascending)
        right_sorted = self._merge_sort(right_half, ascending)
        return self._merge(left_sorted, right_sorted, ascending)

    def sort(self, ascending=True):
        """Sort the singly linked list in O(n log n) time using Merge Sort."""
        self.head = self._merge_sort(self.head, ascending=ascending)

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
    raw = input("Enter integers separated by spaces [42 15 8 23 4 16]: ").strip()

    try:
        numbers = [int(x) for x in raw.split()] if raw else [42, 15, 8, 23, 4, 16]
    except ValueError:
        print("Invalid input. Please enter space-separated integers.")
        return

    for num in numbers:
        linked_list.append(num)

    print("\nOriginal Singly Linked List:")
    linked_list.display()

    order = input("Sort order - (1) Ascending or (2) Descending [1]: ").strip()
    ascending = (order != "2")

    linked_list.sort(ascending=ascending)
    label = "Ascending" if ascending else "Descending"
    print(f"\nSorted Singly Linked List ({label}):")
    linked_list.display()


if __name__ == "__main__":
    main()
