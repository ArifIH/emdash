from flask_cors import CORS
from flask import Flask, jsonify, request
from datetime import datetime
import csv

from db import init_db, DB_PATH, get_conn

app = Flask(__name__)
CORS(app)

# Siapkan database saat aplikasi mulai
init_db()


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "time": datetime.utcnow().isoformat() + "Z",
        "db_location": str(DB_PATH)
    })

@app.post("/upload")
def upload_csv():
    file = request.files.get("file")
    division = request.form.get("division")
    period_type = request.form.get("period_type")

    if not file:
        return {"error": "file tidak ditemukan"}, 400

    conn = get_conn()
    cur = conn.cursor()

    # catat upload
    cur.execute("""
        INSERT INTO uploads (division, period_type, period_date, filename, uploaded_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        division or "UNKNOWN",
        period_type or "daily",
        datetime.now().strftime("%Y-%m-%d"),
        file.filename,
        datetime.now().isoformat()
    ))

    content = file.stream.read().decode("utf-8-sig").splitlines()
    reader = csv.DictReader(content, delimiter=";")

    count = 0

    def to_number(v):
        if not v:
            return None
        return v.replace(",", ".")

    for row in reader:
        indicator = (row.get("indicator") or "").strip()

        # lewati baris kosong
        if not indicator:
            continue

        cur.execute("""
            INSERT INTO kpis (division, indicator, target, actual, unit, period_type, period_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            division or "UNKNOWN",
            indicator,
            to_number(row.get("target")),
            to_number(row.get("actual")),
            row.get("unit"),
            period_type or "daily",
            datetime.now().strftime("%Y-%m-%d")
        ))
        count += 1

    conn.commit()
    conn.close()

    return {
        "status": "ok",
        "inserted": count
    }

@app.get("/kpis")
def list_kpis():
    division = request.args.get("division")

    conn = get_conn()
    cur = conn.cursor()

    if division:
        cur.execute("SELECT * FROM kpis WHERE division = ?", (division,))
    else:
        cur.execute("SELECT * FROM kpis")

    rows = cur.fetchall()
    conn.close()

    data = [dict(row) for row in rows]

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
