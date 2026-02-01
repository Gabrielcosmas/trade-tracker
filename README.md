# Trade Tracker CLI

Trade Tracker is a Python CLI application to manage students and record their trades efficiently using a SQLAlchemy ORM database.

## Features

### Students

- Create a student
- View all students
- Find student by ID
- Delete a student
- View trades associated with a student

### Trades

- Create a trade linked to a student
- View all trades
- Find trade by ID
- Delete a trade

## Project Structure

. ├── Pipfile ├── Pipfile.lock ├── README.md ├── trade_tracker.db └── lib ├── cli.py # Main CLI script ├── helpers.py # Helper functions ├── debug.py # Debugging utilities └── db └── models.py # SQLAlchemy models: Student & Trade

## Setup

1. Install dependencies:

```bash
pipenv install
pipenv shell
```
