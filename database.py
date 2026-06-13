import sqlite3

conn = sqlite3.connect(
    "travel.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history(
id INTEGER PRIMARY KEY,
question TEXT,
answer TEXT
)
""")

conn.commit()


def save_chat(q, a):

    cursor.execute(
        """
        INSERT INTO history
        (question,answer)
        VALUES (?,?)
        """,
        (q, a)
    )

    conn.commit()