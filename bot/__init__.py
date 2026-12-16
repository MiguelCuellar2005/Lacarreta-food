"""Bot de pedidos por WhatsApp.

Por ahora solo existe el blueprint vacío; las rutas (webhook) llegan en el Paso 1.
Todo lo del bot vive en esta carpeta, separado de la web.
"""
from flask import Blueprint

bot_bp = Blueprint('bot', __name__)
