import sqlite3

connection = sqlite3.connect("FEEDBACK.db")
cursor = connection.cursor()

cmd = """
CREATE TABLE IF NOT EXISTS FEEDBACK(
    id INTEGER PRIMARY KEY,
    fullname TEXT NOT NULL,
    usn TEXT NOT NULL,
    contact TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()


cmd = """
INSERT INTO FEEDBACK(fullname, usn, contact, email, message)
VALUES (?, ?, ?, ?, ?)
"""

cursor.execute(cmd, ('TARUN', 'AD057', '34547789', 'tarun@gmail.com', 'nice guy'))
cursor.execute(cmd, ('JOSHI', 'AD058', '345478789', 'joshi@gmail.com', 'bad guy'))
cursor.execute(cmd, ('ANJAN', 'AD059', '34547778', 'anjan@gmail.com', 'good guy'))
connection.commit()


f = cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)

connection.close()
