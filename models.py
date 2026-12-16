"""Modelos de la base de datos (menú, info del restaurante y admin)."""
from flask_login import UserMixin

from extensions import db, login_manager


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
    return db.session.get(Admin, int(user_id))
