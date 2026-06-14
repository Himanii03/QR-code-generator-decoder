QR Code Generator (Python)

A simple Python project to generate QR codes from URLs using the pyqrcode library.

🚀 Features
Generate QR code from a link or text
Save QR code as PNG image
Lightweight and easy to use
🛠️ Tech Stack
Python 3.9
pyqrcode
pypng
📦 Installation
python -m venv qr_env
qr_env\Scripts\activate   # Windows
pip install -r requirements.txt
▶️ Usage
import pyqrcode
import png

link = "https://www.linkedin.com/in/your-profile"
qr = pyqrcode.create(link)
qr.png("qr.png", scale=5)
📁 Output

Generates a QR code image file (qr.png) for the given link.

👩‍💻 Author

Himani
