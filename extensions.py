"""Objetos compartidos (base de datos y login) para la web y el bot.

Viven aquí, y no en app.py, para que otros módulos (por ejemplo bot/)
puedan importarlos sin importar toda la app.
"""
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()
