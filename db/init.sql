-- Crear tablas de usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE,
    password VARCHAR(200)
);

-- Crear tabla de carreras
CREATE TABLE IF NOT EXISTS carreras (
    id SERIAL PRIMARY KEY,
    usuario_id INT REFERENCES usuarios(id) ON DELETE CASCADE,
    nombre VARCHAR(100),
    fecha DATE,
    distancia_km NUMERIC(5, 2),
    tiempo INTERVAL,
    ciudad VARCHAR(100),
    pais VARCHAR(50)
);

-- Crear tabla de archivos (fotos, medallas, videos)
CREATE TABLE IF NOT EXISTS archivos (
    id SERIAL PRIMARY KEY,
    carrera_id INT REFERENCES carreras(id) ON DELETE CASCADE,
    tipo VARCHAR(20), -- foto, medalla, video
    archivo VARCHAR(255)
);

-- Insertar usuario administrador inicial
INSERT INTO usuarios (username, password) values(
'admin', 'pbkdf2:sha256:260000$hUwkQ7symViiMISa$d0e91af1aaef102dd7d1dfe60bf26d26e880aaff2ff3adba4b1ac663359535ac') -- admin123 hasheado con bcrypt
WHERE NOT EXISTS (SELECT 1 FROM usuarios WHERE username='admin');

