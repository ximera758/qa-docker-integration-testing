from flask import Flask
import psycopg2
import os

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host="db",
        database="testdb",
        user="postgres",
        password="postgres"
    )

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/write")
def write():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT);")
    cur.execute("INSERT INTO users (name) VALUES ('Ihor');")
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "written"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
