import sqlite3
from werkzeug.security import generate_password_hash


def init_db():
    con = sqlite3.connect("database.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    testdata = [("khalid", "passord123"), ("test", "test123")]
    for brukernavn, passord in testdata:
        try:
            con.execute("INSERT INTO users (username, password) VALUES (?,?)",
                        (brukernavn, generate_password_hash(passord)))
        except sqlite3.IntegrityError:
            pass

    con.commit()
    con.close()


if __name__ == "__main__":
    init_db()
    print("Ferdig")