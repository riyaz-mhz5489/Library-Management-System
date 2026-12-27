def issue_book(books, issued_books):
    print("Welcome to Book Issue Section ")
    # Get information from user
    book_id = str(input("Enter Book ID"))
    student_id = str(input("Enter Student ID:"))
    # Check if book exists
    if book_id not in books:
        print("Book not found!")
        return
      # Check if book is available
    if not books[book_id]["available"]:
        print("Book is not available for issue!")
        return
      # Issue the book
    books[book_id]["available"] = False
    issued_books[book_id] = student_id
    print("Book issued successfully!")

