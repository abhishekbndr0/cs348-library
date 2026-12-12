# Library App (CS348 Project)

I used Flask + SQLite app for managing books. The tables are Authors, Genres, and Books.

## Run
    python3 -m venv venv && source venv/bin/activate
    pip install flask
    python3 -c "import sqlite3; c=sqlite3.connect('library.db'); c.executescript(open('schema.sql').read()+open('seed.sql').read()); c.commit()"
    python3 app.py

## SQL injection protection
Every query that uses user input is a prepared statement with `?` placeholders (`app.py`).
The report filter (`build_where`) only appends fixed SQL text, and user values go in the parameter list.

## Indexes
| Index | Supports |
|---|---|
| Books(genre_id, rating) | Report: genre + rating filter; genre-average subquery |
| Books(year) | Report: year range filter |
| Books(title) | Book list (ORDER BY title) |
| Authors(name) | Author dropdown |
| Genres(name) | Genre dropdown |

## Transactions
The report runs its three queries inside one transaction. SQLite's isolation level is SERIALIZABLE.
`concurrency_demo.py` shows the difference with and without the transaction.

## AI Usage
- Tools used: Claude (Anthropic)
- Tasks: I used it to discuss the overall approach for the project and troubleshoot issues. Although I wrote all the code myself, Claude gave me feedback and guidance for test cases, sample data, and details with the implementation.
- How I verified/modified the output: I independently ran the application and manually tested each feature (insert, edit, delete, and filtered reports before and after changes). I verified the index choices, tested injection-style inputs, and ran the concurrency script to confirm expected behavior. I also went over the relevant SQLite and Flask documentation to validate implementation decisions and make sure the application did what it was meant to.