books = []
issued_books = []

# ADD BOOKS
def add_books():
    name = input("Enter the book name: ")
    books.append(name)
    print("Book added")

# SHOW BOOKS
def show_books():
    if len(books) == 0:
        print("No books available")
    else:
        print("Books Available:")
        for b in books:
            print(b)

# ISSUE BOOK
def issue_books():
    name = input("Enter the book name: ")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("Book issued")
    else:
        print("Book not available")

# RETURN BOOK
def return_books():
    name = input("Enter the book name: ")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("Book returned")
    else:
        print("Book was not issued")

# MAIN CODE
def library():
    while True:
        print("\n1. Add Books")
        print("2. Show Books")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("Thank You")
            break
        else:
            print("Invalid Choice")
            break

# RUN PROGRAM
library()