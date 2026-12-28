import book
import transactions

issued_books = {}
issued_books = []

def main():
    while True:

        print("\n===== Library Management System =====")
        print("\n1. Add a Book")
        print("\n2. Display all Books")
        print("\n3. Search Book")
        print("\n4. Issue Book")
        print("\n5. Return Book")
        print("\n6. Exit")

        choice = input("Enter a number of your choice: ")

        if choice == "1" :
                book.add_book(book.books)
        elif choice == "2" :
                book.display_book(book.books)

        elif choice == "3" :
                book_id = input("Enter the book id to search: ")
                book.search_book(book.books, book_id)

        elif choice == "4" :
               
                transactions.issue_book( issued_books, book_id)

        elif choice == "5" :
               
                transactions.return_book( issued_books, book_id)

        elif choice == "6" :
               print("Thank you for using our Library System!")
               break

        else : print(" Invalid Inputs !!!")

if __name__ == "__main__" : main() 