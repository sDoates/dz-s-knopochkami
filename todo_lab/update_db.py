import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

# Добавляем колонку is_done
cursor.execute("ALTER TABLE tasks ADD COLUMN is_done INTEGER DEFAULT 0")

conn.commit()
conn.close()

print("Колонка is_done добавлена!")