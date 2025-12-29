import mysql.connector
from datetime import date
# ---------------- DATABASE CONNECTION ----------------
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Niharika_22",
    database="Library_DB"
)
cursor = con.cursor()

# ---------------- ADD BOOK ----------------
def add_book():
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    quantity = int(input("Enter Quantity: "))

    query = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
    cursor.execute(query, (title, author, quantity))
    con.commit()

    print("Book Added Successfully")

# ---------------- VIEW BOOKS ----------------
def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    print("\nAvailable Books:")
    for book in books:
        print(f"ID:{book[0]} | Title:{book[1]} | Author:{book[2]} | Qty:{book[3]}")
# ---------------- DELETE BOOKS ----------------
def remove_book():
    book_id = int(input("Enter Book ID to remove: "))

    # Check if book exists
    cursor.execute("SELECT * FROM books WHERE id=%s", (book_id,))
    book = cursor.fetchone()

    if book:
        cursor.execute("DELETE FROM books WHERE id=%s", (book_id,))
        con.commit()
        print("Book removed successfully")
    else:
        print("Book ID not found")

# ---------------- ISSUE BOOK ----------------
def issue_book():
    student = input("Enter Student Name: ")
    book_id = int(input("Enter Book ID: "))

    cursor.execute("SELECT quantity FROM books WHERE id=%s", (book_id,))
    result = cursor.fetchone()

    if result and result[0] > 0:
        cursor.execute(
            "INSERT INTO issued_books VALUES (%s, %s, %s)",
            (student, book_id, date.today())
        )
        cursor.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE id=%s",
            (book_id,)
        )
        con.commit()
        print("Book Issued Successfully")
    else:
        print("Book Not Available")

# ---------------- RETURN BOOK ----------------
def return_book():
    book_id = int(input("Enter Book ID: "))

    cursor.execute("DELETE FROM issued_books WHERE book_id=%s LIMIT 1", (book_id,))
    cursor.execute(
        "UPDATE books SET quantity = quantity + 1 WHERE id=%s",
        (book_id,)
    )
    con.commit()

    print("Book Returned Successfully")

# ---------------- MAIN MENU ----------------
while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Remove Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_book()
    elif choice == '2':
        view_books()
    elif choice == '3':
        issue_book()
    elif choice == '4':
        return_book()
    elif choice == '5':
        remove_book()  
    elif choice == '6':
        print("Thank You!!!!")
        break
    else:
        print("Invalid Choice")

con.close()