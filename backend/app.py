from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import text
import os

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta'

# Configurar la conexión a PostgreSQL con variables de entorno
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"postgresql://{os.getenv('DB_USER', 'admin')}:{os.getenv('DB_PASSWORD', 'admin')}"
    f"@{os.getenv('DB_HOST', 'localhost')}/{os.getenv('DB_NAME', 'runner_db')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'


class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'  # coincide con la tabla real en PostgreSQL
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)


class Carrera(db.Model):
    __tablename__ = 'carreras'  # coincide con la tabla real en PostgreSQL
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    distancia_km = db.Column(db.Float, nullable=False)
    tiempo = db.Column(db.String(8), nullable=False)
    fecha = db.Column(db.String(10), nullable=False)
    ciudad = db.Column(db.String(10), nullable=False)
    pais = db.Column(db.String(10), nullable=False)


@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'], method='sha256')
        if Usuario.query.filter_by(username=username).first():
            flash('El usuario ya existe')
            return redirect(url_for('register'))
        nuevo_usuario = Usuario(username=username, password=password)
        db.session.add(nuevo_usuario)
        db.session.commit()
        flash('Usuario creado exitosamente')
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = Usuario.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Credenciales incorrectas')
            return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route("/")
@login_required
def dashboard():
    with db.engine.connect() as conn:
        stats = conn.execute(text("""
            SELECT
                COUNT(*) AS total_carreras,
                COALESCE(SUM(distancia_km), 0) AS total_distancia,
                COALESCE(MIN(tiempo), '00:00:00') AS mejor_tiempo,
                COALESCE(MAX(fecha), NULL) AS ultima_carrera
            FROM carreras
            WHERE usuario_id = :u
        """), {"u": current_user.id}).fetchone()

        ultimas_carreras = conn.execute(text("""
            SELECT nombre, distancia_km, fecha, ciudad, pais
            FROM carreras
            WHERE usuario_id = :u
            ORDER BY fecha DESC
            LIMIT 5
        """), {"u": current_user.id}).fetchall()

        carreras = conn.execute(text("""
            SELECT nombre, distancia_km, tiempo
            FROM carreras
            WHERE usuario_id = :u
            ORDER BY fecha ASC
        """), {"u": current_user.id}).fetchall()

    nombres = []
    distancias = []
    tiempos = []

    for carrera in carreras:
        nombres.append(carrera.nombre)
        distancias.append(float(carrera.distancia_km))
        h, m, s = map(int, str(carrera.tiempo).split(":"))
        total_min = h * 60 + m + s / 60
        tiempos.append(round(total_min, 2))

    promedio_tiempo = round(sum(tiempos) / len(tiempos), 2) if tiempos else 0

    return render_template(
        "dashboard.html",
        username=current_user.username,
        stats=stats,
        ultimas_carreras=ultimas_carreras,
        nombres=nombres,
        distancias=distancias,
        tiempos=tiempos,
        promedio_tiempo=promedio_tiempo,
        ciudad="ciudad :o"
    )


@app.route("/cargar", methods=["GET", "POST"])
@login_required
def cargar():
    if request.method == "POST":
        nombre = request.form["nombre"]
        distancia_km = float(request.form["distancia"])
        tiempo = request.form["tiempo"]
        fecha = request.form["fecha"]
        nueva = Carrera(
            usuario_id=current_user.id,
            nombre=nombre,
            distancia_km=distancia_km,
            tiempo=tiempo,
            fecha=fecha
        )
        db.session.add(nueva)
        db.session.commit()
        flash("Carrera agregada exitosamente")
        return redirect(url_for("dashboard"))
    return render_template("cargar.html")

@app.route("/carreras")
@login_required
def ver_carreras():
    carreras = Carrera.query.filter_by(usuario_id=current_user.id).order_by(Carrera.fecha.desc()).all()
    return render_template("carreras.html", carreras=carreras)

if __name__ == "__main__":
    if os.getenv("FLASK_ENV") == "development":
        with app.app_context():
            db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)
