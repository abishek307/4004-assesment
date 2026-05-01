import sqlite3
import hashlib
import secrets

conn = sqlite3.connect("logistics.db")
cursor = conn.cursor()

def hash_password(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

def generate_token():
    return secrets.token_hex(16)

def create_user(username, password, role="Admin"):
    cursor.execute("""
    INSERT OR IGNORE INTO Users VALUES (?,?,?,?)
    """, (username, hash_password(password), role, generate_token()))
    conn.commit()

def login(username, password):
    cursor.execute("""
    SELECT Role FROM Users WHERE Username=? AND Password=?
    """, (username, hash_password(password)))
    return cursor.fetchone()