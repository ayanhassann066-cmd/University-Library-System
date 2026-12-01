# HashMap Implementation

## Custom HashMap

The library system implements a custom HashMap to store and retrieve book records using unique book IDs.

The HashMap contains four storage buckets. A hash function calculates the appropriate bucket by adding the character values of the book ID and applying the modulo operator.

## Collision Handling

Separate chaining is used to handle hash collisions. When multiple book IDs map to the same bucket, their records are stored together without overwriting existing records.

## Storage Example

| Bucket | Book IDs |
|---|---|
| 0 | B002 |
| 1 | B003 |
| 2 | B004 |
| 3 | B001, B005 |

When the fifth book is inserted, it maps to the same bucket as B001. Both records remain accessible independently.

## Searching

The hash function identifies the relevant bucket directly. Only the records within that bucket are searched.

## Time Complexity

- Expected lookup complexity: O(1) when bucket sizes remain bounded and keys are well distributed.
- Worst-case lookup complexity: O(n).
- Hash function complexity: O(k), where k is the length of the book ID.

## Testing

Manual testing verified book insertion, collision handling, searching, sorting, borrowing, returning and duplicate ID rejection.

## Limitations

The HashMap currently uses four fixed buckets without automatic resizing. As the number of books increases, collisions may reduce search efficiency.

Student records continue to use Python's built-in dictionary.