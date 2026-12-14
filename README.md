# Library Management System (SQL Server)

## Project Overview

A complete Library Management System built with SQL Server, Python, Pandas, and SQLAlchemy.

The system manages:

- Authors
- Books
- Members
- Loans
- Late Return Fines

## Features

### Book Management
- Track library books
- Manage available copies
- Associate books with authors

### Loan Management
- Borrow books
- Return books
- Track due dates

### Fine Management
- Automatic late return fine calculation
- Fine balance reporting
- Fine payment processing

### Reporting
- Current borrowed books
- Overdue books
- Outstanding balances
- Member borrowing statistics

## Technologies Used

- SQL Server
- SQL Server Management Studio (SSMS)
- Python
- Pandas
- SQLAlchemy
- Git
- GitHub

## Database Design

Tables:

- Authors
- Books
- Members
- Loans
- Fines
- AuditLog

## Business Rules

- One loan can generate only one fine.
- Fine rate = $0.50 per day late.
- Returned books automatically update inventory.
- Transactions ensure data consistency.

## Future Enhancements

- Reservations
- Email notifications
- Power BI Dashboard
- User Authentication