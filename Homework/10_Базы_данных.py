import sqlite3

con = sqlite3.connect("books.db")
cur = con.cursor()
cur.execute("PRAGMA foreign_keys = ON")

# Задание 1. Создание и наполнение базы данных

cur.execute("""
    CREATE TABLE IF NOT EXISTS Authors (
        id BIGINT PRIMARY KEY,
        First_Name VARCHAR(50) NOT NULL,
        Last_Name VARCHAR(50) NOT NULL,
        Birth_Year INT,
        Death_Year INT,
        Bio TEXT
    );
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS Books (
        id BIGINT PRIMARY KEY,
        Title VARCHAR(255) NOT NULL,
        Published_Date INT,
        Author_id BIGINT NOT NULL,
        FOREIGN KEY (Author_id) REFERENCES Authors(id)
    );
""")

authors = [
    (1, "Лев", "Толстой", 1828, 1910, "Русский писатель"),
    (2, "Федор", "Достоевский", 1821, 1881, "Русский писатель"),
    (3, "Антон", "Чехов", 1860, 1904, "Русский писатель и драматург"),
    (4, "Джордж", "Оруэлл", 1903, 1950, "Британский писатель"),
    (5, "Стивен", "Кинг", 1947, None, "Американский писатель"),
]

books = [
    (1, "Война и мир", 1869, 1),
    (2, "Анна Каренина", 1878, 1),
    (3, "Преступление и наказание", 1866, 2),
    (4, "Идиот", 1869, 2),
    (5, "Вишнёвый сад", 1904, 3),
    (6, "Чайка", 1896, 3),
    (7, "1984", 1949, 4),
    (8, "Скотный двор", 1945, 4),
    (9, "Сияние", 1977, 5),
    (10, "Оно", 1986, 5),
]

cur.executemany("INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);", authors)
cur.executemany("INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?);", books)
con.commit()


# Задание 2. Вывод данных на экран

def show_authors():
    results = cur.execute("SELECT * FROM Authors;")
    for result in results:
        print(result)


def show_books():
    results = cur.execute("SELECT * FROM Books;")
    for result in results:
        print(result)


#Задание 3. Добавление данных

def add_author():
    id = int(input("id автора: "))
    first_name = input("Имя: ")
    last_name = input("Фамилия: ")
    birth_year = int(input("Год рождения: "))
    death_year = input("Год смерти (если жив, нажмите Enter): ")
    if death_year == "":
        death_year = None
    else:
        death_year = int(death_year)
    bio = input("Биография: ")

    cur.execute("INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?);",
                (id, first_name, last_name, birth_year, death_year, bio))
    con.commit()
    print("Автор добавлен!")


def add_book():
    id = int(input("id книги: "))
    title = input("Название книги: ")
    published_date = int(input("Год публикации: "))
    author_id = int(input("id автора: "))

    cur.execute("INSERT INTO Books VALUES (?, ?, ?, ?);",
                (id, title, published_date, author_id))
    con.commit()
    print("Книга добавлена!")


#Задание 4. Меню программы

print("Меню программы:")
print("1) Отобразить данные об авторах;")
print("2) Отобразить данные о книгах;")
print("3) Добавить нового автора;")
print("4) Добавить новую книгу;")
choice = input("Введите соответствующее число (1-4): ")

if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Введено неверное значение")
