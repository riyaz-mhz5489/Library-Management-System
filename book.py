def add_book(books):
    while True:
        book_id = input("Enter the book id: ")
        if book_id in books:
            print('The book already exits.')
        else:
            title = input('Enter the title book: ')
            author = input('Enter the name of the author: ')

            books[book_id] = {
            "title" : title,
            "author" : author,
            "available" : True


            }
            print("Book added successfully.")
        should_continue = input("Want to add another book? (y/n)").lower()
        if should_continue=='n':
             break

def display_book(books):
    for book_id, details in books.items():
        print("Book ID: ", book_id)
        for key, values in details.items():
                 print(key, ":", values)



def search_book(books, book_id):
    if book_id in books:
          print("Book_id:", book_id)
          for key, values in books[book_id].items():
               print(key, ":", values)
    else:
         print("book not found")
     
     

books={
    "101": {
    "title": "Python",
    "author": "John",
    "available": True
    },
    "102": {
    "title": "Java",
    "author": "David",
    "available": True
    },

    "103": {
        "title": "DAA",
        "author": "John",
        "available": True
    },

    "104": {
        "title": "Multimedia",
        "author": "David",
        "available": True
    },

    "105": {
            "title": "crypto",
            "author": "John",
            "available": True
        },
     "106": {
            "title": "Web tech",
            "author": "David",
            "available": True
        }

}



