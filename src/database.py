import sqlite3


DATABASE_NAME = "candidates.db"


def create_table():
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            skills TEXT,
            score INTEGER
        )
    """)

    connection.commit()
    connection.close()


def insert_candidate(name, email, phone, skills, score):

    create_table()

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO candidates
        (name, email, phone, skills, score)
        VALUES (?, ?, ?, ?, ?)
    """, (name, email, phone, skills, score))

    connection.commit()
    connection.close()


def get_candidates():

    create_table()

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM candidates
        ORDER BY score DESC
    """)

    candidates = cursor.fetchall()

    connection.close()

    return candidates


def delete_candidates():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM candidates")

    connection.commit()
    connection.close()