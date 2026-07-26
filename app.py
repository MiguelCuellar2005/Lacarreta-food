from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
import cloudinary
import cloudinary.uploader

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('Secret_key', 'clave-local-desarrollo')

cloudinary.config(
    cloud_name = os.environ.get('CLOUDINARY_CLOUD_NAME'),
    api_key    = os.environ.get('CLOUDINARY_API_KEY'),
    api_secret = os.environ.get('CLOUDINARY_API_SECRET'),
    secure     = True
)

DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///lacarreta.db')
if DATABASE_URL.startswith('postgres://'):
    DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql+psycopg2://', 1)
elif DATABASE_URL.startswith('postgresql://'):
    DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+psycopg2://', 1)
app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['UPLOAD_FOLDER'] = 'static/images'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# ── Modelos ───────────────────────────────────────────────────────────────────

class Admin(UserMixin, db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

class Categoria(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    nombre   = db.Column(db.String(100), nullable=False)
    orden    = db.Column(db.Integer, default=0)
    platos   = db.relationship('Plato', backref='categoria', lazy=True)

class Plato(db.Model):
    id           = db.Column(db.Integer, primary_key=True)
    nombre       = db.Column(db.String(100), nullable=False)
    descripcion  = db.Column(db.String(300))
    precio       = db.Column(db.Integer, nullable=False)
    imagen       = db.Column(db.String(200))
    disponible   = db.Column(db.Boolean, default=True)
    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'), nullable=False)

class InfoRestaurante(db.Model):
    id        = db.Column(db.Integer, primary_key=True)
    clave     = db.Column(db.String(50), unique=True, nullable=False)
    valor     = db.Column(db.String(300))

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

# ── Rutas públicas ────────────────────────────────────────────────────────────

@app.route('/')
def index():
    categorias = Categoria.query.order_by(Categoria.orden).all()
    info = {i.clave: i.valor for i in InfoRestaurante.query.all()}
    return render_template('index.html', categorias=categorias, info=info)

@app.route('/menu')
def menu():
    categorias = Categoria.query.order_by(Categoria.orden).all()
    info = {i.clave: i.valor for i in InfoRestaurante.query.all()}
    return render_template('menu.html', categorias=categorias, info=info)

# ── Login / Logout ────────────────────────────────────────────────────────────

@app.route('/admin/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        admin = Admin.query.filter_by(username=username).first()
        if admin and check_password_hash(admin.password, password):
            login_user(admin)
            return redirect(url_for('dashboard'))
        flash('Usuario o contraseña incorrectos')
    return render_template('login.html')

@app.route('/admin/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# ── Panel admin ───────────────────────────────────────────────────────────────

@app.route('/admin')
@login_required
def dashboard():
    categorias = Categoria.query.order_by(Categoria.orden).all()
    platos     = Plato.query.all()
    info       = {i.clave: i.valor for i in InfoRestaurante.query.all()}
    return render_template('dashboard.html', categorias=categorias, platos=platos, info=info)

# ── CRUD Categorías ───────────────────────────────────────────────────────────

@app.route('/admin/categoria/nueva', methods=['POST'])
@login_required
def nueva_categoria():
    nombre = request.form['nombre']
    orden  = request.form.get('orden', 0)
    cat    = Categoria(nombre=nombre, orden=int(orden))
    db.session.add(cat)
    db.session.commit()
    flash('Categoría creada correctamente')
    return redirect(url_for('dashboard'))

@app.route('/admin/categoria/eliminar/<int:id>')
@login_required
def eliminar_categoria(id):
    cat = Categoria.query.get_or_404(id)
    db.session.delete(cat)
    db.session.commit()
    flash('Categoría eliminada')
    return redirect(url_for('dashboard'))

# ── CRUD Platos ───────────────────────────────────────────────────────────────

@app.route('/admin/plato/nuevo', methods=['POST'])
@login_required
def nuevo_plato():
    nombre       = request.form['nombre']
    descripcion  = request.form['descripcion']
    precio       = request.form['precio']
    categoria_id = request.form['categoria_id']
    disponible   = 'disponible' in request.form
    imagen_url = None

    if 'imagen' in request.files:
        file = request.files['imagen']
        if file.filename != '':
            resultado = cloudinary.uploader.upload(file, folder='lacarreta')
            imagen_url = resultado['secure_url']

    plato = Plato(nombre=nombre, descripcion=descripcion,
                  precio=int(precio), categoria_id=int(categoria_id),
                  disponible=disponible, imagen=imagen_url)
    db.session.add(plato)
    db.session.commit()
    flash('Plato agregado correctamente')
    return redirect(url_for('dashboard'))

@app.route('/admin/plato/eliminar/<int:id>')
@login_required
def eliminar_plato(id):
    plato = Plato.query.get_or_404(id)
    db.session.delete(plato)
    db.session.commit()
    flash('Plato eliminado')
    return redirect(url_for('dashboard'))

@app.route('/admin/plato/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_plato(id):
    plato      = Plato.query.get_or_404(id)
    categorias = Categoria.query.all()
    if request.method == 'POST':
        plato.nombre       = request.form['nombre']
        plato.descripcion  = request.form['descripcion']
        plato.precio       = int(request.form['precio'])
        plato.categoria_id = int(request.form['categoria_id'])
        plato.disponible   = 'disponible' in request.form
        if 'imagen' in request.files:
            file = request.files['imagen']
            if file.filename != '':
                resultado = cloudinary.uploader.upload(file, folder='lacarreta')
                plato.imagen = resultado['secure_url']
        db.session.commit()
        flash('Plato actualizado')
        return redirect(url_for('dashboard'))
    return render_template('editar_plato.html', plato=plato, categorias=categorias)

# ── Info restaurante ──────────────────────────────────────────────────────────

@app.route('/admin/info', methods=['POST'])
@login_required
def actualizar_info():
    campos = ['telefono', 'direccion', 'horario', 'instagram', 'facebook', 'whatsapp']
    for campo in campos:
        valor = request.form.get(campo, '')
        info  = InfoRestaurante.query.filter_by(clave=campo).first()
        if info:
            info.valor = valor
        else:
            db.session.add(InfoRestaurante(clave=campo, valor=valor))
    db.session.commit()
    flash('Información actualizada correctamente')
    return redirect(url_for('dashboard'))

@app.route('/admin/logo', methods=['POST'])
@login_required
def actualizar_logo():
    if 'logo' in request.files:
        file = request.files['logo']
        if file.filename != '':
            resultado = cloudinary.uploader.upload(file, folder='lacarreta', public_id='logo', overwrite=True)
            info = InfoRestaurante.query.filter_by(clave='logo_url').first()
            if info:
                info.valor = resultado['secure_url']
            else:
                db.session.add(InfoRestaurante(clave='logo_url', valor=resultado['secure_url']))
            db.session.commit()
            flash('Logo actualizado correctamente')
    return redirect(url_for('dashboard'))

# ── Inicializar base de datos ─────────────────────────────────────────────────

def inicializar_db():
    with app.app_context():
        db.create_all()
        if not Admin.query.first():
            admin = Admin(
                username='admin',
                password=generate_password_hash(os.environ.get('ADMIN_PASSWORD', 'admin1234'))
            )
            db.session.add(admin)

        info_inicial = {
            'telefono':  '312 522 8192',
            'direccion': 'Cra 6 No 3-05 B/El Progreso, Garzón',
            'horario':   'Lunes a Domingo desde las 5:00 p.m.',
            'instagram': 'lacarretafoodgarzon',
            'facebook':  'lacarretafoodgarzon',
            'whatsapp':  '3125228192',
        }
        for clave, valor in info_inicial.items():
            if not InfoRestaurante.query.filter_by(clave=clave).first():
                db.session.add(InfoRestaurante(clave=clave, valor=valor))

        db.session.commit()

with app.app_context():
    db.create_all()
    if not Admin.query.first():
        admin = Admin(
            username='admin',
            password=generate_password_hash(os.environ.get('ADMIN_PASSWORD', 'admin1234'))
        )
        db.session.add(admin)
        info_inicial = {
            'telefono':  '312 522 8192',
            'direccion': 'Cra 6 No 3-05 B/El Progreso, Garzón',
            'horario':   'Lunes a Domingo desde las 5:00 p.m.',
            'instagram': 'lacarretafoodgarzon',
            'facebook':  'lacarretafoodgarzon',
            'whatsapp':  '3125228192',
        }
        for clave, valor in info_inicial.items():
            db.session.add(InfoRestaurante(clave=clave, valor=valor))
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)