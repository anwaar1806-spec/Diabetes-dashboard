import sqlite3
import hashlib

DB_NAME = "users.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    conn.execute('''CREATE TABLE IF NOT EXISTS users
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         name TEXT NOT NULL,
         email TEXT UNIQUE NOT NULL,
         password TEXT NOT NULL)''')
    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(name, email, password):
    try:
        conn = get_connection()
        conn.execute("INSERT INTO users (name, email, password) VALUES (?,?,?)",
                     (name, email, hash_password(password)))
        conn.commit()
        conn.close()
        return True
    except:
        return False

def login_user(email, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=? AND password=?",
                (email, hash_password(password)))
    user = cur.fetchone()
    conn.close()
    return user