import sqlite3

# Establish a connection to the SQLite database (creates it if it doesn't exist)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create the python_programming table if it doesn't already exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS python_programming (
        id INTEGER PRIMARY KEY,
        name TEXT,
        grade INTEGER
    )
''')

# Insert student records into the table
student_data = [
    (55, "Carl Davis", 61),
    (66, "Dennis Fredrickson", 88),
    (77, "Jane Richards", 78),
    (12, "Peyton Sawyer", 45),
    (2, "Lucas Brooke", 99)
]
cursor.executemany("INSERT INTO python_programming (id, name, grade) VALUES (?, ?, ?)", student_data)

# Retrieve and display students with grades between 60 and 80
cursor.execute("SELECT * FROM python_programming WHERE grade BETWEEN 60 AND 80")
print("Students with grades ranging from 60 to 80:")
for student in cursor.fetchall():
    print(student)

# Update Carl Davis’s grade to 65
cursor.execute("UPDATE python_programming SET grade = 65 WHERE name = 'Carl Davis'")

# Remove Dennis Fredrickson’s record from the table
cursor.execute("DELETE FROM python_programming WHERE name = 'Dennis Fredrickson'")

# Update grades to 80 for all students with an id greater than 55
cursor.execute("UPDATE python_programming SET grade = 80 WHERE id > 55")

# Save the changes and close the database connection
conn.commit()
conn.close()

print("Database modifications completed successfully.")