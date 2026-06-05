import sqlite3

# Подключение к базе данных
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Создание таблицы (если не существует)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
    )
''')
conn.commit()

# Функция добавления студента
def add_student(name, age):
    cursor.execute(
        "INSERT INTO students (name, age) VALUES (?, ?)",
        (name, age)
    )
    conn.commit()

# Функция получения всех студентов
def get_student():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    for student in students:
        print(student)

# Функция обновления возраста студента
def update_student(student_id, new_age):
    cursor.execute(
        "UPDATE students SET age = ? WHERE id = ?",
        (new_age, student_id)
    )
    conn.commit()

# Функция удаления студента
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()

# Добавление студентов
add_student("EBIK", 67)
add_student("MAKSNOST", 52)
add_student("EXA", 69)

print("После добавления:")
get_student()

# Обновление возраста студента с ID=1
update_student(1, 68)
print("\nПосле обновления:")
get_student()

# Удаление студента с ID=2
delete_student(2)
print("\nПосле удаления:")
get_student()

# Закрытие соединения
conn.close()
