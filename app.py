from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Data awal (sama seperti di script SAW kamu)
suppliers = [
    {"nama": "Supplier A", "harga": 10000, "kualitas": 85, "waktu": 90},
    {"nama": "Supplier B", "harga": 9000,  "kualitas": 80, "waktu": 85},
    {"nama": "Supplier C", "harga": 11000, "kualitas": 90, "waktu": 95},
    {"nama": "Supplier D", "harga": 8500,  "kualitas": 75, "waktu": 80},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/suppliers", methods=["GET"])
def get_suppliers():
    return jsonify(suppliers)

@app.route("/api/suppliers", methods=["POST"])
def add_supplier():
    data = request.json
    suppliers.append(data)
    return jsonify({"status": "ok"})

@app.route("/api/saw", methods=["POST"])
def hitung_saw():
    body = request.json
    data = body["suppliers"]
    bobot = body["bobot"]  # {"harga": 0.4, "kualitas": 0.35, "waktu": 0.25}

    min_harga    = min(s["harga"]    for s in data)
    max_kualitas = max(s["kualitas"] for s in data)
    max_waktu    = max(s["waktu"]    for s in data)

    hasil = []
    for s in data:
        rh = min_harga / s["harga"]
        rk = s["kualitas"] / max_kualitas
        rw = s["waktu"] / max_waktu
        v  = bobot["harga"]*rh + bobot["kualitas"]*rk + bobot["waktu"]*rw
        hasil.append({**s, "nilai": round(v, 4)})

    hasil.sort(key=lambda x: x["nilai"], reverse=True)
    return jsonify(hasil)

if __name__ == "__main__":
    app.run(debug=True)