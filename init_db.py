import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("attendx.db")

with open("schema.sql") as f:
    conn.executescript(f.read())

# Akun admin default
try:
    conn.execute(
        "INSERT INTO users (nama, email, password, role) VALUES (?, ?, ?, ?)",
        ("Administrator", "admin@attendx.com", generate_password_hash("admin123"), "admin"),
    )
    conn.commit()
    print("Admin dibuat: admin@attendx.com / admin123")
except sqlite3.IntegrityError:
    print("Admin sudah ada.")

conn.close()
print("Database siap.")