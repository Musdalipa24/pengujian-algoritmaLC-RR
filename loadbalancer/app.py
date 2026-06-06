from flask import Flask
import requests

app = Flask(__name__)

servers = [
    "http://kasir1:5000",
    "http://kasir2:5000"
]

rr_index = 0


# ROUND ROBIN
@app.route("/rr")
def round_robin():

    global rr_index

    server = servers[rr_index]

    rr_index = (rr_index + 1) % len(servers)

    response = requests.get(server)

    return response.text



# LEAST CONNECTIONS
@app.route("/lc")
def least_connections():

    koneksi = []

    for server in servers:
        jumlah = int(
            requests.get(f"{server}/connections").text
        )
        koneksi.append(jumlah)

    index_server = koneksi.index(min(koneksi))

    response = requests.get(
        servers[index_server]
    )

    return response.text


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)