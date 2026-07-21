def check_borrowing(overdue_books, status):
    # Priority: overdue first
    if overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"


success_count = 0  # counter for successful borrowing

while True:
    name = input("\nEnter student name (type 'exit' to stop): ").strip()

    if name.lower() == "exit":
        break

    # normalize inputs using .lower()
    overdue = input("Do you have overdue books? (yes/no): ").strip().lower()
    status = input("Enter status (active/suspended): ").strip().lower()

    result = check_borrowing(overdue, status)

    if result == "Borrowing allowed":
        try:
            books = int(input("How many books do you want to borrow? "))

            if books <= 0:
                print(" Invalid number of books. Please enter at least 1.")
            elif books > 3:
                print(" You can only borrow up to 3 books.")
                print(" Borrowing allowed: 3 books only.")
                success_count += 1
            else:
                print(f" Borrowing allowed: {books} book(s).")
                success_count += 1

        except ValueError:
            print("⚠️ Invalid input. Please enter a number.")
    else:
        print(f"❌ {result}")

print(f"\nTotal students allowed to borrow: {success_count}")