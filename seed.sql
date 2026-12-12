INSERT INTO Authors(name) VALUES ('Frank Herbert'),('Ursula K. Le Guin'),('Agatha Christie'),('Isaac Asimov'),('Jane Austen'),('George Orwell');
INSERT INTO Genres(name) VALUES ('Sci-Fi'),('Mystery'),('Classic'),('Fantasy');
INSERT INTO Books(title,author_id,genre_id,year,pages,rating) VALUES
('Dune',1,1,1965,412,4.6),('Children of Dune',1,1,1976,444,4.0),
('The Left Hand of Darkness',2,1,1969,304,4.3),('The Dispossessed',2,1,1974,387,4.4),
('A Wizard of Earthsea',2,4,1968,183,4.2),('The Tombs of Atuan',2,4,1971,163,3.9),
('Murder on the Orient Express',3,2,1934,256,4.5),('And Then There Were None',3,2,1939,272,4.7),
('The ABC Murders',3,2,1936,256,4.1),('Foundation',4,1,1951,255,4.3),('I, Robot',4,1,1950,253,4.0),
('Pride and Prejudice',5,3,1813,279,4.5),('Emma',5,3,1815,474,3.9),
('1984',6,3,1949,328,4.6),('Animal Farm',6,3,1945,112,4.2);