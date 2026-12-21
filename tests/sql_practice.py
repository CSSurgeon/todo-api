import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

query = """
SELECT done, COUNT(*) FROM todos GROUP BY done;
"""

for row in cursor.execute(query):
    print(row)


conn.close()
