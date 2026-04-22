def library():
    while True:
        print("1. Add books")
        print("2. Show books")
        print("3. Issue books")
        print("4. Return books")
        print("5. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice")

# Start the program
library()
