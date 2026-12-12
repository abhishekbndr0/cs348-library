import sqlite3

c = sqlite3.connect("library.db")

queries = [
    ("Report: genre + rating filter", "SELECT title FROM Books WHERE genre_id = 1 AND rating >= 4.3"),
    ("Report: year range filter",     "SELECT title FROM Books WHERE year >= 1960 AND year <= 1980"),
    ("Book list: ORDER BY title",     "SELECT title FROM Books ORDER BY title"),
    ("Author dropdown",               "SELECT author_id, name FROM Authors ORDER BY name"),
    ("Genre dropdown",                "SELECT genre_id, name FROM Genres ORDER BY name"),
    ("Rating-only filter (no index)", "SELECT title FROM Books WHERE rating >= 4.3"),
]

for label, sql in queries:
    print(label)
    for row in c.execute("EXPLAIN QUERY PLAN " + sql):
        print("    ", row[3])