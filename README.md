 # Personal Finance Tracker (CLI)

A simple command-line personal finance tracker built with Python and SQLite.
This project allows users to record income and expense transactions, optionally categorize them, and store all data persistently in a local database.

This project was built to practice Python fundamentals, SQL, and working with relational databases.

## Features
- Add income and expense transactions via CLI
- Optional transaction categories (auto-created if they don't exist)
- Persistent storage using SQLite
- Safe, parameterized SQL queries
- Simple and readable program structure

## Tech Stack
- Python 3
- SQLite
- Standard library only (sqlite3)

## How to Run
1. Clone the repository
2. Change directory to the correct path
3. Once in correct path type -> ```python report.py```
4. To delete all saved data in the database, run -> ```reset_db.py```

## Example Use
```
--- Add Transaction---
Amount: 2500
Type (income/expense): income
Date (YYYY-MM-DD): 2026-01-18
Description: Paycheck
Category: Salary

Transaction Saved.
```
## Learning Goals
This project focuses on:
- Structuring a Python program using main()
- Using SQLite for local data persistence
- Writing parameterized SQL queries to prevent injection
- Handling optional user input cleanly
- Understanding database connections and transactions
- Gaining familiarity with the `sqlite3` module through hands-on practice and documentation

## Future Upgrades
- Add input validation
- Menu-based CLI nav
- View recent transactions

## Notes
This project is for learning and portfolio purposes only.
   
