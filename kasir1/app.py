from flask import Flask
import time

app = Flask(__name__)

jumlah_pelanggan = 0

@app.route("/")
def layani():
    global jumlah_pelanggan

    jumlah_pelanggan += 1

    time.sleep(2)

    jumlah_pelanggan -= 1

    return f"Pelayanan oleh KASIR A"

@app.route("/connections")
def connections():
    return str(jumlah_pelanggan)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)