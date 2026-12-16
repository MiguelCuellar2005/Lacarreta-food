"""Pruebas mínimas: la web y el panel funcionan igual que antes."""
from conftest import login
from extensions import db
from models import Plato


def test_inicio_carga(client):
    assert client.get('/').status_code == 200


def test_menu_muestra_platos(client, plato):
    r = client.get('/menu')
    assert r.status_code == 200
    assert 'Hamburguesa de búfalo' in r.get_data(as_text=True)


def test_admin_pide_login(client):
    r = client.get('/admin')
    assert r.status_code == 302
    assert '/admin/login' in r.headers['Location']


def test_login_malo_no_entra(client):
    client.post('/admin/login', data={'username': 'admin', 'password': 'mala'})
    assert client.get('/admin').status_code == 302


def test_login_y_panel(client, plato):
    r = login(client)
    assert r.status_code == 302
    r = client.get('/admin')
    assert r.status_code == 200
    assert 'Hamburguesa de búfalo' in r.get_data(as_text=True)


def test_editar_plato_sin_imagen(client, plato):
    login(client)
    r = client.post(f'/admin/plato/editar/{plato.id}', data={
        'nombre': 'Hamburguesa doble', 'descripcion': 'Doble carne',
        'precio': '25000', 'categoria_id': str(plato.categoria_id),
    })
    assert r.status_code == 302
    p = db.session.get(Plato, plato.id)
    assert p.nombre == 'Hamburguesa doble'
    assert p.precio == 25000
    assert p.disponible is False  # sin la casilla marcada


def test_blueprint_del_bot_registrado(app):
    assert 'bot' in app.blueprints
