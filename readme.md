runner-tracker/
│
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── templates/
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── carreras.html
│   └── uploads/
│       ├── fotos/
│       ├── medallas/
│       └── videos/
├── db/
│   └── init.sql
│
├── docker-compose.yml
├── Dockerfile
└── requirements.txt

✨ Funcionalidades para el Dashboard
Resumen de estadísticas:

Total de carreras.

Distancia total recorrida.

Mejor tiempo.

Última carrera registrada.

Acceso rápido:

Botón para agregar nueva carrera.

Enlace a la lista completa de carreras.

Visualización gráfica (opcional):

Un gráfico de barras con las distancias de las últimas carreras usando Chart.js.
----
Entonces el flujo recomendado sería:

Crear y activar el virtualenv (solo la primera vez):

bash
Copy
Edit
python3 -m venv venv
source venv/bin/activate
Instalar las dependencias:

bash
Copy
Edit
pip install -r requirements.txt
Ahora sí usar el make dev (o correr flask run) dentro del entorno virtual activado.

Si quieres, puedo ayudarte a armar un .env para las variables o un script para activar todo. ¿Quieres?
---
