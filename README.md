
# University Library Management System

## Project Overview

The University Library Management System is a Python-based
application designed to manage library books, students,
borrowing, returns, overdue fines and waiting lists.

The system demonstrates object-oriented programming,
data structures, algorithms and input validation.

## Main Features

- Add new books to the library.
- Search for books using unique book IDs.
- Display books alphabetically using Bubble Sort.
- Borrow and return books.
- Enforce a maximum of two borrowed books per student.
- Apply a 21-day borrowing period.
- Calculate overdue fines of £0.50 per book per day.
- Manage waiting lists using the FIFO principle.
- Prevent duplicate records and waiting-list entries.
- Validate user inputs.

## Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

## Object-Oriented Programming

The application uses three main classes:

- Book: Stores book information, availability and waiting lists.
- Student: Stores student information and borrowed books.
- Loan: Manages borrowing dates, due dates, return dates
  and overdue fine calculations.

## Data Structures and Algorithms

- Dictionaries for storing books and students.
- Lists for storing loans and borrowed books.
- FIFO queues for managing waiting lists.
- Bubble Sort for alphabetical book sorting.
- Bubble Sort time complexity: O(n²).

## How to Run

Open the project folder in Visual Studio Code.

Run the following command in the terminal:

    py main.py

## Menu Options

1. Add a Book
2. Search for a Book
3. View All Books
4. Borrow a Book
5. Return a Book
6. Exit

## Testing

The application was manually tested for successful borrowing,
returning, duplicate prevention, overdue fine calculations,
alphabetical sorting, FIFO priority and invalid inputs.

## Current Limitations

- Data is stored in memory during execution.
- Changes are not retained after restarting the application.
- Students are predefined within the program.
- The application uses a command-line interface.
- Waiting-list reservations do not automatically expire.

## Future Improvements

- Persistent database storage.
- Student registration functionality.
- Graphical user interface.
- Automated overdue reminders.
- Waiting-list cancellation and expiry.
