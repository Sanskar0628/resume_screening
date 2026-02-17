import sqlite3

def save_candidate(name, skills, score):

    conn = sqlite3.connect("candidates.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates(
            name TEXT,
            skills TEXT,
            score REAL
        )
    """)

    cursor.execute(
        "INSERT INTO candidates VALUES (?, ?, ?)",
        (name, ", ".join(skills), score)
    )

    conn.commit()
    conn.close()
