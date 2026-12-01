from timeit import timeit
from pathlib import Path
import random

# Load existing classes and sorting function without running the menu
source = Path("main.py").read_text(encoding="utf-8-sig")

import ast

tree = ast.parse(source)
definitions = [
    node for node in tree.body
    if isinstance(node, (ast.ClassDef, ast.FunctionDef))
]

exec(compile(ast.Module(body=definitions, type_ignores=[]),
             "main.py", "exec"))

print("===== PERFORMANCE AND SCALABILITY TEST =====")

for size in [100, 500, 1000]:
    books = HashMap(4)
    book_list = []

    titles = list(range(size))
    random.Random(42).shuffle(titles)

    for i in range(size):
        book_id = f"B{i:04d}"
        book = Book(book_id, f"Book {titles[i]:04d}", "Test Author")
        books[book_id] = book
        book_list.append(book)

    search_id = book_id

    search_time = timeit(
        lambda: books[search_id], number=10000
    ) / 10000

    sort_time = timeit(
        lambda: bubble_sort_books(book_list.copy()), number=3
    ) / 3

    print(f"\nNumber of books: {size}")
    print(f"HashMap search: {search_time * 1000000:.3f} microseconds")
    print(f"Bubble Sort: {sort_time * 1000:.3f} milliseconds")