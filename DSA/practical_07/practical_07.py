"""
DSA Practical 07: Circular Queue using Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        """Insert an element at the rear while keeping rear.next pointing to front."""
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
            new_node.next = self.front
        else:
            new_node.next = self.front
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def dequeue(self):
        """Remove and return the front element while maintaining circular linkage."""
        if self.is_empty():
            raise IndexError("Circular Queue Underflow: Queue is empty.")
        removed = self.front.data
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
        self.size -= 1
        return removed

    def peek(self):
        """Return the front element without removing it."""
        if self.is_empty():
            raise IndexError("Circular Queue is empty.")
        return self.front.data

    def display(self):
        """Traverse and display the circular queue from front back to front."""
        if self.is_empty():
            print("Circular Queue is empty.")
            return
        elements = []
        current = self.front
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.front:
                break
        print("Front -> " + " -> ".join(elements) + " -> (back to Front)")


def main():
    cq = CircularLinkedQueue()

    while True:
        print("\n====== CIRCULAR QUEUE USING LINKED LIST ======")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Display Circular Queue")
        print("5. Queue Size")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                val = input("Enter element to enqueue: ").strip()
                if not val:
                    print("Value cannot be empty.")
                    continue
                cq.enqueue(val)
                print(f"Enqueued '{val}' successfully.")
            elif choice == "2":
                print(f"Dequeued element: {cq.dequeue()}")
            elif choice == "3":
                print(f"Front element: {cq.peek()}")
            elif choice == "4":
                cq.display()
            elif choice == "5":
                print(f"Queue size: {cq.size}")
            elif choice == "6":
                print("Exiting program.")
                break
            else:
                print("Invalid choice. Please enter 1-6.")
        except IndexError as e:
            print(e)


if __name__ == "__main__":
    main()
