class HashMap:
    def __init__(self, size=4):
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.count = 0

    def hash_function(self, key):
        return sum(ord(char) for char in key) % self.size

    def __setitem__(self, key, value):
        index = self.hash_function(key)
        bucket = self.buckets[index]

        for i, (stored_key, stored_value) in enumerate(bucket):
            if stored_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.count += 1

    def __getitem__(self, key):
        index = self.hash_function(key)

        for stored_key, value in self.buckets[index]:
            if stored_key == key:
                return value

        raise KeyError(key)

    def __contains__(self, key):
        index = self.hash_function(key)

        for stored_key, value in self.buckets[index]:
            if stored_key == key:
                return True

        return False

    def __len__(self):
        return self.count

    def items(self):
        return [
            (key, value)
            for bucket in self.buckets
            for key, value in bucket
        ]

    def values(self):
        return [value for key, value in self.items()]

    def keys(self):
        return [key for key, value in self.items()]

    def display_buckets(self):
        for index, bucket in enumerate(self.buckets):
            print(f"Bucket {index}: {[key for key, value in bucket]}")       
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True
        self.waiting_list = []
        
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.borrowed_books = []
        
        
            
class Loan:
    def __init__(self, student_id, book_id, borrow_date):
        from datetime import timedelta

        self.student_id = student_id
        self.book_id = book_id
        self.borrow_date = borrow_date
        self.due_date = borrow_date + timedelta(days=21)
        self.return_date = None

    def calculate_fine(self):
        from datetime import date

        end_date = self.return_date or date.today()
        overdue_days = (end_date - self.due_date).days

        if overdue_days > 0:
            return overdue_days * 0.50

        return 0.0
6

        
        
student1 = Student("S001", "Alex Johnson")

students = {}
students[student1.student_id] = student1

student2 = Student("S002", "Sarah Wilson")
students[student2.student_id] = student2

student3 = Student("S003", "James Brown")
students[student3.student_id] = student3



loans = []
print("Registered Students:", list(students.keys()))
print("Total Loans:", len(loans))


print("Student ID:", student1.student_id)
print("Student Name:", student1.name)
print("Borrowed Books:", student1.borrowed_books)


from datetime import date

loan1 = Loan("S001", "B001", date(2026, 12, 1))

print("Loan Student ID:", loan1.student_id)
print("Loan Book ID:", loan1.book_id)
print("Borrow Date:", loan1.borrow_date)
print("Due Date:", loan1.due_date)
print("Return Date:", loan1.return_date)

       
def bubble_sort_books(book_list):
    n = len(book_list)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if book_list[j].title.lower() > book_list[j + 1].title.lower():
                book_list[j], book_list[j + 1] = book_list[j + 1], book_list[j]

    return book_list

books = HashMap(4)
        
book1 = Book("B001", "Python Programming", "John Smith")
books[book1.book_id] = book1

book2 = Book("B002", "Data Structures", "Jane Wilson")
books[book2.book_id] = book2

book3 = Book("B003", "Algorithms Explained", "David Brown")
books[book3.book_id] = book3

print("Book ID:", book1.book_id)
print("Title:", book1.title)
print("Author:", book1.author)
print("Available:", book1.is_available)
print("\nBooks stored in the library:")

for book_id, book in books.items():
    print(book_id, "-", book.title, "-", book.author)

print("Welcome to the University Library Management System!")

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add a Book")
    print("2. Search for a Book")
    print("3. View All Books")
    print("4. Borrow a Book")
    print("5. Return a Book")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print("\n--- Add a New Book ---")

        book_id = input("Enter Book ID: ").strip()
        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()

        if not book_id or not title or not author:
            print("Error: All fields are required.")

        elif book_id in books:
            print("Error: This Book ID already exists!")

        else:
            new_book = Book(book_id, title, author)
            books[book_id] = new_book
            print("Book added successfully!")
            print("\n--- HashMap Storage Buckets ---")
            books.display_buckets()

    
    elif choice == "2":
        print("\n--- Search for a Book ---")

        search_id = input("Enter Book ID to search: ").strip()

        if search_id in books:
            book = books[search_id]

            print("Book ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Available:", book.is_available)

        else:
            print("Book not found!")


    elif choice == "3":
        print("\n--- All Library Books ---")

        if not books:
            print("No books available in the library.")

        else:
            sorted_books = bubble_sort_books(list(books.values()))

            for book in sorted_books:
                print("-------------------------")
                print("Book ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print("Available:", book.is_available)

            
    elif choice == "4":
        print("\n--- Borrow a Book ---")

        student_id = input("Enter Student ID: ").strip()
        book_id = input("Enter Book ID: ").strip()

        if student_id not in students:
            print("Error: Student not found!")

        elif book_id not in books:
            print("Error: Book not found!")

        else:
            student = students[student_id]
            book = books[book_id]

           
            if not book.is_available:
                if book_id in student.borrowed_books:
                    print("You have already borrowed this book!")
                elif student_id in book.waiting_list:
                    print("You are already on the waiting list!")
                else:
                    book.waiting_list.append(student_id)
                    print("Book is currently unavailable.")
                    print("You have been added to the waiting list.")
                    print("Queue Position:", len(book.waiting_list))

                
            elif book.waiting_list and book.waiting_list[0] != student_id:
                print("This book is reserved for the next student on the waiting list!")


            elif len(student.borrowed_books) >= 2:
                print("Error: Maximum 2 books allowed per student!")

            else:
                from datetime import date

                new_loan = Loan(student_id, book_id, date.today())
                loans.append(new_loan)

                student.borrowed_books.append(book_id)
                book.is_available = False
                
                if student_id in book.waiting_list:
                    book.waiting_list.remove(student_id)


                print("Book borrowed successfully!")
                print("Student:", student.name)
                print("Book:", book.title)
                print("Borrow Date:", new_loan.borrow_date)
                print("Due Date:", new_loan.due_date)

                
    elif choice == "5":
        print("\n--- Return a Book ---")

        student_id = input("Enter Student ID: ").strip()
        book_id = input("Enter Book ID: ").strip()

        if student_id not in students:
            print("Error: Student not found!")

        elif book_id not in books:
            print("Error: Book not found!")

        else:
            student = students[student_id]
            book = books[book_id]

            if book_id not in student.borrowed_books:
                print("Error: This student has not borrowed this book!")

            else:
                for loan in loans:
                    if loan.student_id == student_id and loan.book_id == book_id and loan.return_date is None:
                        loan.return_date = date.today()
                        student.borrowed_books.remove(book_id)
                        book.is_available = True

                        print("Book returned successfully!")
                        print("Student:", student.name)
                        print("Book:", book.title)
                        print("Return Date:", loan.return_date)
                        print(f"Overdue Fine: £{loan.calculate_fine():.2f}")
                        
                        if book.waiting_list:
                            print("Next Student on Waiting List:", book.waiting_list[0])

                        break


    elif choice == "6":
        print("Exiting the Library System")
        break

    else:
        print("Invalid choice! Please enter 1-6.")
