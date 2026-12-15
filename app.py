from flask import Flask, render_template, request
import sqlite3 as sql
from werkzeug.security import generate_password_hash, check_password_hash
from db import init_db
init_db()

app = Flask(__name__)

def get_db():
    con = sql.connect("database.db", timeout=10)
    con.row_factory = sql.Row
    return con

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    con = get_db()
    user = con.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    con.close()

    if user and check_password_hash(user['password'], password):
        return render_template('result.html', msg=f"Velkommen, {username}!")
    return render_template('index.html', error="Feil brukernavn eller passord")

@app.route('/enternew')
def new_user():
    return render_template('student.html')

@app.route('/addrec', methods=['POST'])
def addrec():
    username = request.form['username']
    password = request.form['password']

    try:
        with get_db() as con:
            con.execute(
                "INSERT INTO users (username, password) VALUES (?,?)",
                (username, generate_password_hash(password))
            )
        msg = "Bruker opprettet"
    except sql.IntegrityError:
        msg = "Brukernavnet finnes allerede"
    except sql.Error as e:
        msg = f"Feil: {e}"

    return render_template("result.html", msg=msg)

@app.route('/list')
def list_users():
    con = get_db()
    rows = con.execute("SELECT id, username FROM users").fetchall()
    con.close()
    return render_template('list.html', rows=rows)

if __name__ == "__main__":
    app.run(debug=True)