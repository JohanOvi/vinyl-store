CREATE DATABASE vinyl_store;

USE vinyl_store;

CREATE TABLE vinyls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    artista VARCHAR(100) NOT NULL,
    genero VARCHAR(50),
    precio DECIMAL(10,2),
    stock INT,
    release_date DATE,
    imagen_url TEXT
);


INSERT INTO vinyls 
(titulo, artista, genero, precio, stock, release_date, imagen_url)
VALUES
('Thriller', 'Michael Jackson', 'Pop', 120.00, 5, '1982-11-30', 'https://upload.wikimedia.org/wikipedia/en/5/55/Michael_Jackson_-_Thriller.png'),
('Back in Black', 'AC/DC', 'Rock', 95.00, 3, '1980-07-25', 'https://upload.wikimedia.org/wikipedia/commons/9/92/ACDC_Back_in_Black.png'),
('Random Access Memories', 'Daft Punk', 'Electronic', 150.00, 4, '2013-05-17', 'https://i.scdn.co/image/ab67616d0000b2739b9b36b0e22870b9f542d937');

