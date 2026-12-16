"""Configuración de pruebas: usa una base de datos SQLite temporal."""
import os
import sys
import tempfile

import pytest

# Antes de importar la app: BD temporal y clave de admin conocida.
_db_dir = tempfile.mkdtemp()
os.environ['DATABASE_URL'] = 'sqlite:///' + os.path.join(_db_dir, 'test.db')
os.environ['ADMIN_PASSWORD'] = 'clave-de-prueba'
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app as flask_app  # noqa: E402
from extensions import db  # noqa: E402
from models import Categoria, Plato  # noqa: E402


@pytest.fixture
def app():
    flask_app.config['TESTING'] = True
    with flask_app.app_context():
        yield flask_app
        Plato.query.delete()
        Categoria.query.delete()
        db.session.commit()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def plato(app):
    cat = Categoria(nombre='Hamburguesas', orden=1)
    db.session.add(cat)
    db.session.commit()
    p = Plato(nombre='Hamburguesa de búfalo', descripcion='Con queso',
              precio=18000, categoria_id=cat.id, disponible=True)
    db.session.add(p)
    db.session.commit()
    return p


def login(client):
    return client.post('/admin/login', data={'username': 'admin', 'password': 'clave-de-prueba'})
