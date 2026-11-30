# Functional Testing

The University Library Management System was tested manually to verify its functionality and borrowing rules.

## Test Results

| Test | Expected Result | Status |
|---|---|---|
| Book search | Correct book details displayed | Pass |
| Invalid book ID | Error message displayed | Pass |
| Bubble Sort | Books displayed alphabetically | Pass |
| Book borrowing | Loan created successfully | Pass |
| Borrowing restriction | Third book rejected | Pass |
| Book returning | Book availability restored | Pass |
| On-time return | Fine of £0.00 | Pass |
| Five-day overdue loan | Fine of £2.50 | Pass |
| FIFO waiting list | First waiting student receives priority | Pass |

## Testing Method

Manual functional testing was conducted using the application terminal. Temporary test dates were used to verify overdue fine calculations.

## Testing Evidence

Screenshots of actual program outputs are included in the coursework report.

## Testing Limitations

Large-scale performance testing and automated unit testing were not conducted. Algorithm complexity was evaluated theoretically.