from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("library.db")
    conn.row_factory = sqlite3.Row
    return conn


def get_authors_and_genres(conn):
    authors = conn.execute("SELECT author_id, name FROM Authors ORDER BY name").fetchall()
    genres = conn.execute("SELECT genre_id, name FROM Genres ORDER BY name").fetchall()
    return authors, genres


# insert / update / delete Books

@app.route("/")
def list_books():
    conn = get_db()
    books = conn.execute("""
        SELECT b.book_id, b.title, a.name AS author, g.name AS genre, b.year, b.pages, b.rating
        FROM Books b
        JOIN Authors a ON a.author_id = b.author_id
        JOIN Genres g ON g.genre_id = b.genre_id
        ORDER BY b.title
    """).fetchall()
    conn.close()
    return render_template("books.html", books=books)


@app.route("/book/new", methods=["GET", "POST"])
def new_book():
    conn = get_db()
    if request.method == "POST":
        f = request.form
        conn.execute(
            "INSERT INTO Books (title, author_id, genre_id, year, pages, rating) VALUES (?, ?, ?, ?, ?, ?)",
            (f["title"], f["author_id"], f["genre_id"], f["year"], f["pages"], f["rating"]))
        conn.commit()
        conn.close()
        return redirect("/")
    authors, genres = get_authors_and_genres(conn)
    conn.close()
    return render_template("book_form.html", book=None, authors=authors, genres=genres)


@app.route("/book/<int:book_id>/edit", methods=["GET", "POST"])
def edit_book(book_id):
    conn = get_db()
    if request.method == "POST":
        f = request.form
        conn.execute(
            "UPDATE Books SET title = ?, author_id = ?, genre_id = ?, year = ?, pages = ?, rating = ? WHERE book_id = ?",
            (f["title"], f["author_id"], f["genre_id"], f["year"], f["pages"], f["rating"], book_id))
        conn.commit()
        conn.close()
        return redirect("/")
    book = conn.execute("SELECT * FROM Books WHERE book_id = ?", (book_id,)).fetchone()
    authors, genres = get_authors_and_genres(conn)
    conn.close()
    return render_template("book_form.html", book=book, authors=authors, genres=genres)


@app.route("/book/<int:book_id>/delete", methods=["POST"])
def delete_book(book_id):
    conn = get_db()
    conn.execute("DELETE FROM Books WHERE book_id = ?", (book_id,))
    conn.commit()
    conn.close()
    return redirect("/")


# report with filters

def build_where(args):
    conditions = []
    params = []
    if args.get("genre_id"):
        conditions.append("b.genre_id = ?")
        params.append(args["genre_id"])
    if args.get("year_min"):
        conditions.append("b.year >= ?")
        params.append(args["year_min"])
    if args.get("year_max"):
        conditions.append("b.year <= ?")
        params.append(args["year_max"])
    if args.get("rating_min"):
        conditions.append("b.rating >= ?")
        params.append(args["rating_min"])
    if args.get("rating_max"):
        conditions.append("b.rating <= ?")
        params.append(args["rating_max"])
    if conditions:
        return " WHERE " + " AND ".join(conditions), params
    return "", params


@app.route("/report")
def report():
    conn = get_db()
    conn.execute("BEGIN")
    where, params = build_where(request.args)

    rows = conn.execute("""
        SELECT b.title, a.name AS author, g.name AS genre, b.year, b.pages, b.rating, s.genre_avg
        FROM Books b
        JOIN Authors a ON a.author_id = b.author_id
        JOIN Genres g ON g.genre_id = b.genre_id
        JOIN (SELECT genre_id, AVG(rating) AS genre_avg
              FROM Books
              GROUP BY genre_id) AS s ON s.genre_id = b.genre_id
    """ + where + " ORDER BY b.title", params).fetchall()

    stats = conn.execute(
        "SELECT COUNT(*) AS n, AVG(b.rating) AS avg_rating, AVG(b.pages) AS avg_pages FROM Books b" + where,
        params).fetchone()

    authors, genres = get_authors_and_genres(conn)
    conn.commit()
    conn.close()
    return render_template("report.html", rows=rows, stats=stats, genres=genres, sel=request.args)


if __name__ == "__main__":
    app.run(debug=True)