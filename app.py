from flask import Flask, jsonify, request, render_template
import sqlite3
import time
import os

app = Flask(__name__)

# === CREAR BASE DE DATOS (SI NO EXISTE) ===
DB_NAME = "benchmarks.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS benchmarks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    avg_time REAL,
                    total_time REAL,
                    timestamp TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

# === RUTA PRINCIPAL ===
@app.route('/')
def home():
    return render_template('index.html')

# === GUARDAR RESULTADO DE BENCHMARK ===
@app.route('/save_benchmark', methods=['POST'])
def save_benchmark():
    data = request.json
    name = data.get('name')
    avg_time = data.get('avg_time')
    total_time = data.get('total_time')
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO benchmarks (name, avg_time, total_time, timestamp) VALUES (?, ?, ?, ?)",
              (name, avg_time, total_time, timestamp))
    conn.commit()
    conn.close()

    return jsonify({"status": "ok", "message": "Benchmark guardado correctamente."})

# === CONSULTAR HISTORIAL DE BENCHMARKS ===
@app.route('/get_benchmarks')
def get_benchmarks():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT id, name, avg_time, total_time, timestamp FROM benchmarks ORDER BY id DESC LIMIT 10")
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(debug=True)
