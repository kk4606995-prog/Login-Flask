import sqlite3
from werkzeug.security import generate_password_hash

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
print("Ferdig")