"""
DSA Practical 06: Queue using Linked List
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        """Insert an element at the rear of the queue."""
        new_node = Node(data)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def dequeue(self):
        """Remove and return the front element of the queue."""
        if self.is_empty():
            raise IndexError("Queue Underflow: Cannot dequeue from an empty queue.")
        removed = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return removed

    def peek(self):
        """Return the front element without removing it."""
        if self.is_empty():
            raise IndexError("Queue is empty.")
        return self.front.data

    def display(self):
        """Display all queue elements from front to rear."""
        if self.is_empty():
            print("Queue is empty.")
            return
        current = self.front
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print("Front -> " + " -> ".join(elements) + " -> Rear")


def main():
    queue = LinkedQueue()

    while True:
        print("\n========== QUEUE USING LINKED LIST ==========")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Display Queue")
        print("5. Queue Size")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                val = input("Enter element to enqueue: ").strip()
                if not val:
                    print("Value cannot be empty.")
                    continue
                queue.enqueue(val)
                print(f"Enqueued '{val}' successfully.")
            elif choice == "2":
                removed = queue.dequeue()
                print(f"Dequeued element: {removed}")
            elif choice == "3":
                print(f"Front element: {queue.peek()}")
            elif choice == "4":
                queue.display()
            elif choice == "5":
                print(f"Queue size: {queue.size}")
            elif choice == "6":
                print("Exiting program.")
                break
            else:
                print("Invalid choice. Please enter 1-6.")
        except IndexError as e:
            print(e)


if __name__ == "__main__":
    main()
