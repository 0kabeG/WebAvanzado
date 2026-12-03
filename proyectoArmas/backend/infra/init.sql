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


    -- Consulta cursoAvanzado/backend/infra/init.sql para ver cómo se organiza el ejemplo.
    -- Revisa la definición y las columnas de la tabla de tu proyecto antes de adaptar los modelos.
    -- Verifica la estructura de la base existente antes de ejecutar un script de inicialización.
    CREATE TABLE IF NOT EXISTS guns(
id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
name VARCHAR(50) NOT NULL,
model VARCHAR(50) NOT NULL,
caliber VARCHAR(100) NOT NULL
);

INSERT INTO guns (name, model, caliber)
VALUES
('FX','FX-05', '5.56mm'),
('Glok', 'G17', '9x19mm');