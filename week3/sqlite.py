import sqlite3

# Connect to (or create) a database
connection = sqlite3.connect("example.db")

cursor = connection.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL
# )
# """)

# users = [
#     ("mia chan", "003033"),
#     ("anai san", "00305533"),
#     ("msd tan", "003553"),
# ]

# cursor.executemany("""
#     INSERT INTO users (name, phone)
#     VALUES (?, ?)
# """, users)

# cursor.execute("SELECT name, phone FROM users ORDER BY id")

# for row in cursor.fetchall():
#     print(row)


# sql= "UPDATE users SET name = 'Bj chan' WHERE name = 'mia chan'"
# cursor.execute(sql)

# cursor.execute("SELECT * FROM users LIMIT 5 OFFSET 2")

# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS orders (
#         id INTEGER PRIMARY KEY,
#         user_id INTEGER NOT NULL REFERENCES users(id),
#         total_cents INTEGER NOT NULL
#     )
# """)

cursor.execute("""
    INSERT INTO orders (user_id, total_cents)
    SELECT id, 2450
    FROM users
    WHERE name = ?
""", ("Bj chan",))

  

connection.commit()
connection.close()