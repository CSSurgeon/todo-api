import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

query = """
SELECT 
    users.username, 
    COUNT(todos.id)
FROM users
JOIN todos ON users.id = todos.user_id
GROUP BY users.id, users.username;"""

for row in cursor.execute(query):
    print(row)


conn.close()
