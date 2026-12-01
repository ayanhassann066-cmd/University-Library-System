# Algorithms and Complexity Analysis

## Bubble Sort

Bubble Sort displays library books alphabetically by title by comparing and swapping adjacent elements.

- Average-case complexity: O(n²).
- Worst-case complexity: O(n²).

## FIFO Waiting List

Students who request an unavailable book earlier receive priority over later requests.

- Appending a student: amortised O(1).
- Accessing the first student: O(1).
- Removing the first student: O(n).

## Custom HashMap

Book records are stored in four buckets using a character-based modulo hash function.

Separate chaining handles collisions by storing multiple records within the same bucket.

- Hash calculation: O(k), where k is the key length.
- Expected lookup with bounded bucket sizes: O(1) for fixed-length keys.
- Worst-case lookup: O(n).

Because the number of buckets is fixed, lookup efficiency may decrease as the collection grows.

## Alternative Approaches

Merge Sort could improve sorting performance to O(n log n). A deque could improve FIFO operations. Dynamic HashMap resizing could reduce collisions as the library grows.

These complexity values represent theoretical analysis rather than measured execution times.