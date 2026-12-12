CREATE TABLE Authors (
  author_id INTEGER PRIMARY KEY,
  name TEXT
);

CREATE TABLE Genres (
  genre_id INTEGER PRIMARY KEY,
  name TEXT
);

CREATE TABLE Books (
  book_id INTEGER PRIMARY KEY,
  title TEXT,
  author_id INTEGER,
  genre_id INTEGER,
  year INTEGER,
  pages INTEGER,
  rating REAL,
  FOREIGN KEY (author_id) REFERENCES Authors(author_id),
  FOREIGN KEY (genre_id) REFERENCES Genres(genre_id)
);

CREATE INDEX idx_books_genre_rating ON Books(genre_id, rating);
CREATE INDEX idx_books_year ON Books(year);
CREATE INDEX idx_books_title ON Books(title);
CREATE INDEX idx_authors_name ON Authors(name);
CREATE INDEX idx_genres_name ON Genres(name);