from sqlalchemy import create_engine, text
from werkzeug.security import generate_password_hash

def init_db(engine):
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id SERIAL PRIMARY KEY,
                username VARCHAR(50) UNIQUE,
                password VARCHAR(200)
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS carreras (
                id SERIAL PRIMARY KEY,
                usuario_id INT,
                nombre VARCHAR(100),
                fecha DATE,
                distancia_km NUMERIC(5,2),
                tiempo INTERVAL,
                ciudad VARCHAR(100),
                pais VARCHAR(50)
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS archivos (
                id SERIAL PRIMARY KEY,
                carrera_id INT,
                tipo VARCHAR(20), -- foto, medalla, video
                archivo VARCHAR(255)
            );
        """))

        admin = conn.execute(text("SELECT 1 FROM usuarios WHERE username='admin'")).fetchone()
        if not admin:
            conn.execute(text(
                "INSERT INTO usuarios (username, password) VALUES (:u, :p)",
                {"u": "admin", "p": generate_password_hash("admin123")}
            ))
