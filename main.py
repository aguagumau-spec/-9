import sqlite3

# Створення бази даних
connection = sqlite3.connect("AnimalKingdom.db")
cursor = connection.cursor()

# Створення таблиці Animals
cursor.execute("""
CREATE TABLE Animals (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    "Назва звіра" TEXT,
    "Тип звіра" TEXT
)
""")

# Додавання п'яти звірів
animals = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець")
]

cursor.executemany("""
INSERT INTO Animals ("Назва звіра", "Тип звіра")
VALUES (?, ?)
""", animals)

# Заміна Орла на Сокола
cursor.execute("""
UPDATE Animals
SET "Назва звіра" = 'Сокіл'
WHERE "Назва звіра" = 'Орел'
""")

# Виведення всіх ссавців
print("Звірі типу Ссавець:")
cursor.execute("""
SELECT * FROM Animals
WHERE "Тип звіра" = 'Ссавець'
""")

for animal in cursor.fetchall():
    print(animal)

# Виведення всіх записів
print("\nУсі звірі:")
cursor.execute("SELECT * FROM Animals")

for animal in cursor.fetchall():
    print(animal)

# Закриття з'єднання
connection.commit()
connection.close()
