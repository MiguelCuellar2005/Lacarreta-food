import qrcode
from PIL import Image

# Link de la página web
URL = "https://lacarreta-food.onrender.com"

# Generar QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(URL)
qr.make(fit=True)

# Crear imagen con colores del restaurante
img = qr.make_image(fill_color="#C0392B", back_color="white")
img.save("qr_lacarreta.png")

print("✅ Código QR generado: qr_lacarreta.png")