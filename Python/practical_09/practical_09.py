import random
import threading
import time


# Shared resource
seats = {1: None, 2: None, 3: None, 4: None, 5: None}

# Lock for synchronization
seat_lock = threading.Lock()


def book_ticket(user_name, seat_number):
    thread_name = threading.current_thread().name
    print(f"[{thread_name}] {user_name} is trying to book Seat {seat_number}...")

    # Simulate processing time outside the critical section
    time.sleep(random.uniform(0.3, 1.0))

    # Critical section
    with seat_lock:
        if seat_number not in seats:
            print(f"ERROR: {user_name} requested invalid Seat {seat_number}.")
            return

        if seats[seat_number] is None:
            seats[seat_number] = user_name
            print(f"SUCCESS: {user_name} booked Seat {seat_number}")
        else:
            print(
                f"FAILED: {user_name} could not book Seat "
                f"{seat_number}. Already booked by {seats[seat_number]}"
            )


def main():
    users = [
        ("User 1", 1),
        ("User 2", 2),
        ("User 3", 1),
        ("User 4", 3),
        ("User 5", 2),
        ("User 6", 4),
        ("User 7", 5),
        ("User 8", 3),
    ]

    threads = []
    for idx, (user_name, seat_number) in enumerate(users, start=1):
        thread = threading.Thread(
            target=book_ticket,
            args=(user_name, seat_number),
            name=f"Thread-{idx}",
        )
        threads.append(thread)
        thread.start()

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

    # Display final booking status
    print("\n========== FINAL BOOKING STATUS ==========")
    for seat_number, user_name in seats.items():
        if user_name is None:
            print(f"Seat {seat_number}: Available")
        else:
            print(f"Seat {seat_number}: Booked by {user_name}")


if __name__ == "__main__":
    main()
