CREATE TABLE IF NOT EXISTS users (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    surname VARCHAR(100) NOT NULL,
    address VARCHAR(255) 
);

INSERT INTO users (name, email, surname, address)
VALUES 
    ('Alan', 'alien@hotmail.com', 'Perez', 'Ciudad de México'),
    ('Carlos', 'carlos@gmail.com', 'Garcia', 'Tamaulipas'),
    ('Romelia', 'rome@gmail.com', 'Matuz', 'Oaxaca'),
    ('Jose', 'jluis@gmail.com', 'Revilla', 'Chihuahua'),
    ('Daniel', 'daniel@gmail.com', 'Chuc', 'Trabasco');