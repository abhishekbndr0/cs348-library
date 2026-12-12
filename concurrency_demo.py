import sqlite3

DB = "library.db"

# isolation_level=None means that we write BEGIN and COMMIT ourselves
reader = sqlite3.connect(DB, isolation_level=None, timeout=0.2)
writer = sqlite3.connect(DB, isolation_level=None, timeout=0.2)

def mystery_stats(conn):
    return conn.execute(
        "SELECT COUNT(*), AVG(rating) FROM Books WHERE genre_id = 2").fetchone()

print("--- 1. Report WITHOUT a transaction ---")
n, _ = mystery_stats(reader) # query 1 (rows)
writer.execute("INSERT INTO Books (title, author_id, genre_id, year, pages, rating) "
               "VALUES ('Temp Book', 3, 2, 2000, 100, 1.0)") # someone else inserts
_, avg = mystery_stats(reader) # query 2 (statistics)
print("count from query 1 =", n, "| average from query 2 =", round(avg, 2),
      "(average already includes the new row: inconsistent)")
writer.execute("DELETE FROM Books WHERE title = 'Temp Book'")

print("--- 2. Report WITH a transaction ---")
reader.execute("BEGIN")
n, _ = mystery_stats(reader)
try:
    writer.execute("INSERT INTO Books (title, author_id, genre_id, year, pages, rating) "
                   "VALUES ('Temp Book', 3, 2, 2000, 100, 1.0)")
    print("writer was NOT blocked")
except sqlite3.OperationalError as e:
    print("writer blocked while the report transaction is open:", e)
_, avg = mystery_stats(reader)
print("count =", n, "| average =", round(avg, 2), "(same snapshot: consistent)")
reader.execute("COMMIT")
