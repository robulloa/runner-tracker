# Variables
PYTHON=python3
APP=backend/app.py

# Puerto Flask
PORT=5000

# 1️⃣ Inicia solo PostgreSQL en Docker
db-up:
	docker-compose up -d db

# 2️⃣ Detiene PostgreSQL
db-down:
	docker-compose down

# 3️⃣ Ejecuta Flask localmente con recarga automática
dev:
	export FLASK_APP=$(APP); \
	export FLASK_ENV=development; \
	DB_HOST=localhost DB_USER=admin DB_PASSWORD=admin DB_NAME=runner_db flask run --host=0.0.0.0 --port=$(PORT)

# 4️⃣ Reconstruye y levanta toda la app en producción
prod:
	docker-compose up --build

# 5️⃣ Detiene todo (DB y app)
stop:
	docker-compose down
