# HashMap Implementation

The University Library Management System uses Python dictionaries as hash maps to store book and student records.

## Implementation

- Book IDs are used as unique keys for book objects.
- Student IDs are used as unique keys for student objects.
- Dictionary lookups allow efficient retrieval of individual records.

## Time Complexity

- Searching: O(1) average case.
- Insertion: O(1) average case.
- Deletion: O(1) average case.
- Worst-case performance: O(n).

## Justification

Hash maps were selected instead of unsorted lists because they provide more efficient retrieval of records using unique identifiers.