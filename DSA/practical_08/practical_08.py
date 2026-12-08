"""
DSA Practical 08: Circular Queue using Arrays (Fixed-size Python List)
"""


class CircularArrayQueue:
    def __init__(self, capacity=5):
        if capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, data):
        """Insert an element into the circular buffer."""
        if self.is_full():
            raise OverflowError("Circular Queue Overflow: Queue is full.")
        if self.is_empty():
            self.front = 0
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = data

    def dequeue(self):
        """Remove and return the front element from the circular buffer."""
        if self.is_empty():
            raise IndexError("Circular Queue Underflow: Queue is empty.")
        removed = self.queue[self.front]
        self.queue[self.front] = None
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        return removed

    def peek(self):
        """Return the front element without removing it."""
        if self.is_empty():
            raise IndexError("Circular Queue is empty.")
        return self.queue[self.front]

    def display(self):
        """Display logical order from front to rear and underlying array slots."""
        if self.is_empty():
            print("Circular Queue is empty. Buffer:", self.queue)
            return
        elements = []
        idx = self.front
        while True:
            elements.append(str(self.queue[idx]))
            if idx == self.rear:
                break
            idx = (idx + 1) % self.capacity
        print("Queue Order : " + " -> ".join(elements))
        print(f"Array Buffer: {self.queue} (front={self.front}, rear={self.rear})")


def main():
    try:
        cap_raw = input("Enter circular queue capacity [5]: ").strip()
        capacity = int(cap_raw) if cap_raw else 5
        cq = CircularArrayQueue(capacity)
    except ValueError as e:
        print(f"Invalid capacity: {e}")
        return

    while True:
        print("\n====== CIRCULAR QUEUE USING ARRAYS ======")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Peek")
        print("4. Display Queue")
        print("5. Check Empty / Full")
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
                print(f"Empty: {cq.is_empty()} | Full: {cq.is_full()}")
            elif choice == "6":
                print("Exiting program.")
                break
            else:
                print("Invalid choice. Please enter 1-6.")
        except (OverflowError, IndexError) as e:
            print(e)


if __name__ == "__main__":
    main()
