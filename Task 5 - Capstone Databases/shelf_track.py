#Import 
import sqlite3

def create_table(cursor, conn):
    #Ceate the Table
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS book(
        ID INTEGER PRIMARY KEY,
        Title TEXT NOT NULL,
        AuthorID INTEGER NOT NULL,
        Qty INTEGER NOT NULL
        ) '''
    )

    # Create the author table with id as primary key
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS author(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        country TEXT NOT NULL
        ) '''
    )
    conn.commit()

def update_book(cursor, conn):
    try:
        # Prompt user for the book ID to update
        id = int(input("Enter the Book ID to update: "))
        
        # Fetch current details using INNER JOIN to get book and author info
        cursor.execute('''
            SELECT book.title, book.qty, author.name, author.country, book.authorID
            FROM book
            INNER JOIN author ON book.authorID = author.id
            WHERE book.id = ?
            ''', (id,))
        book_details = cursor.fetchone()
        
        # Check if the book exists
        if not book_details:
            print(f"No book found with ID {id}.")
            return
        
        # Display the current details
        current_title, current_qty, author_name, author_country, author_id = book_details
        print("\nCurrent Details:")
        print(f"Title: {current_title}")
        print(f"Quantity: {current_qty}")
        print(f"Author's Name: {author_name}")
        print(f"Author's Country: {author_country}")
        print(f"Author's ID: {author_id}")

        # Display Update options 
        print("What would you like to update?")
        print("1. Quantity (default)")  
        print("2. Title")
        print("3. Author's Name and Country") 
        print("4. Author's ID")
        print("5. All")
        
        # Get user choice
        choice = input("Enter your choice (1-5, default 1): ") or "1"
        
        # Handle the user's choice
        if choice == "1":
            # Update the quantity
            qty = int(input("Enter new Quantity: "))
            cursor.execute('''UPDATE book SET qty = ? WHERE id = ?''', (qty, id))

        elif choice == "2":
            # Update the title
            title = input("Enter new Title: ")
            cursor.execute('''UPDATE book SET title = ? WHERE id = ?''', (title, id))

        elif choice == "3":
            # Update the author's name and country in the author table
            author_name = input("Enter new Author's Name: ")
            country = input("Enter new Author's Country: ")
            cursor.execute('''
                UPDATE author 
                SET name = ?, country = ? 
                WHERE id = (SELECT authorID FROM book WHERE id = ?)
            ''', (author_name, country, id))

        elif choice == "4":
            # Update the authorID to associate the book with a different author
            authorID = int(input("Enter new Author ID: "))
            cursor.execute('''UPDATE book SET authorID = ? WHERE id = ?''', (authorID, id))

        elif choice == "5":
            # Update everything
            title = input("Enter new Title: ")
            qty = int(input("Enter new Quantity: "))
            author_name = input("Enter new Author's Name: ")
            country = input("Enter new Author's Country: ")
            cursor.execute('''UPDATE book SET title = ?, qty = ? WHERE id = ?''', (title, qty, id))
            cursor.execute('''
                UPDATE author 
                SET name = ?, country = ? 
                WHERE id = (SELECT authorID FROM book WHERE id = ?)
            ''', (author_name, country, id))

        else:
            # Fallback for invalid input we will default to qty only
            print("Invalid choice, updating Quantity only")
            qty = int(input("Enter new Quantity: "))
            cursor.execute('''UPDATE book SET qty = ? WHERE id = ?''', (qty, id))
        
        # Save the changes
        conn.commit()
        print("Updated")
    
    except ValueError:
        # Handle invalid inputs for ID or Quantity
        print("ID and Quantity must be numbers")


def add_book(cursor, conn):
    #Adding a book to the Table
    print("\nYou are Adding a New Book! Please enter its details!\n")
    try:
        ID = int(input("\nBook ID: "))
        Title = input("\nBook Title: ")
        AuthorID = int(input("\nAuthor ID: "))
        Qty = int(input("\nQuantity: "))
    except ValueError:
        print("ID and Qty must be numbers")
        return

    #Add the book to the table
    cursor.execute('''
        INSERT INTO book (ID, Title, AuthorID, Qty)
        VALUES (?, ?, ?, ?)
    ''', (ID, Title, AuthorID, Qty))
    conn.commit() #Saving/Confirming
    print(f"{Title} has been added!")

def delete_book(cursor, conn):
    #Deleting a book from the database
    print("\nDelete a book using its ID\n")
    #Loop if wrong input
    while True:
        try:
            #Prompt User for the ID
            id = int(input("Book ID: ").strip())

            #Execute the Delete prompt
            cursor.execute('''
                DELETE FROM book WHERE id = ?
            ''', (id,))
            conn.commit()
            print("Book deleted!")

            #Check if Book was actually deleted
            if cursor.rowcount > 0:
                print(f"Book with ID {id} has been deleted.")
            else:
                print(f"No book found with this ID: {id}.")
            break

        except ValueError:
            print("Please Enter a Valid Book ID")
            continue

def search(cursor):
    #Search for a book
    print("\nYou Are Search for a Book\n")
    search = input("\nEnter Book ID or Title: ")
    #Making sure ID or Title so there is no Error
    try:
        search_id = int(search)
        cursor.execute('''SELECT * FROM book WHERE id = ?''', (search_id,))
    except ValueError:
        cursor.execute('''SELECT * FROM book WHERE title LIKE ?''', (f"%{search}%",))
    books = cursor.fetchall()

    #When book has or has not been found
    if books:
        print("Books found:")
        for book in books:
            print("\n DETAILS \n")
            print("-" * 40)
            print(f"ID: {book[0]}") 
            print(f"Title: {book[1]}")
            print(f"Author ID: {book[2]}") 
            print(f"Quantity: {book[3]}")
            print("-" * 40)
    else:
        print("No book of this Title or ID has been found.")

def view_all_books(cursor):
    # Method to view all books details 
    cursor.execute('''
        SELECT book.title, author.name, author.country
        FROM book
        INNER JOIN author ON book.authorID = author.id
    ''')
    books = cursor.fetchall()
    labels = ["Title", "Author's Name", "Author's Country"]
    if books:
        print("\nThe Details of All Books\n")
        # Using Zip and Inner Join as suggested in the task notes
        for book in books:
            print("Details")
            print("-" * 40)  
            for label, value in zip(labels, book):
                print(f"{label}: {value}")
            print("-" * 50)
    else:
        print("No books found.")

def menu():
    #Main Menu for Options
    print("\n Welcome to the EbookStore! \n")
    print("1. Enter book")
    print("2. Update book")
    print("3. Delete book")
    print("4. Search books")
    print("5. View Details of All Books")
    print("0. Exit")
    choice = input("Enter your choice: ")
    return choice

def main_loop():
    #Connecting to Sqlite
    conn = sqlite3.connect("ebookstore.db")
    cursor = conn.cursor()

    create_table(cursor, conn)
    
    #Populate database with sample books
    cursor.executemany('''
        INSERT OR REPLACE INTO book (id, title, authorID, qty)
        VALUES (?, ?, ?, ?)
    ''', [
        (3001, "A Tale of Two Cities", 1290, 30),
        (3002, "Harry Potter and the Philosopher's Stone", 8937, 40),
        (3003, "The Lion, the Witch and the Wardrobe", 2356, 25),
        (3004, "The Lord of the Rings", 6380, 37),
        (3005, "Alice’s Adventures in Wonderland", 5620, 12)
    ])

    #Populate author table
    cursor.executemany('''
        INSERT OR REPLACE INTO author (id, name, country)
        VALUES (?, ?, ?)
    ''', [
        (1290, "Charles Dickens", "England"),
        (8937, "J.K. Rowling", "England"),
        (2356, "C.S. Lewis", "Ireland"),
        (6380, "J.R.R. Tolkien", "South Africa"),
        (5620, "Lewis Carroll", "England")
    ])
    conn.commit()

    while True:
        choice = menu()
        
        if choice == '1':
            add_book(cursor, conn)
        elif choice == "2":
            update_book(cursor, conn)
        elif choice == "3":
            delete_book(cursor, conn)
        elif choice == "4":
            search(cursor)
        elif choice == "5":
            view_all_books(cursor)
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice")

    conn.close()

main_loop()
