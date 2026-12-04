#Simple Book Management System..

books_collection = []

while True:
    user_input = input("Enter command : ")
    # print(user_input)


    if user_input.startswith("ADD"):
        book_details = user_input[3:]
        title, author = book_details.split(",")
        title = title.strip()
        author = author.strip()
        # print(title)
        # print(author)
        book_exists = False
        for book in books_collection:
            book["title"] == title
            book_exists = True
            break
        if book_exists :
            print("Book already exists!!")
        else:
            new_book = {
                "title" : title,
                "author" : author
            }   

            books_collection.append(new_book)
            print("Book added successfully")
            # print(books_collection)


    elif user_input.startswith("SEARCH"):
        title = user_input[6:].strip()
        found = False
        for book in books_collection:
            if book["title"] == title:
                found = True
                print(f"Title = {book['title']}, Author = {book['author']}")
                break
        if not found:
            print("Book not found!")


    elif user_input.startswith("REMOVE"):
        title = user_input[6:].strip()
        removed = False
        for book in books_collection:
            if book["title"] == title:
                books_collection.remove(book)
                print("Book removed successfully.")
                removed = True
                break    
        if not removed:
            print("Book not found.")
    elif user_input == "EXIT":
        print("Exiting Program...")
        break
    else:
        print("Invalid Command")