import sqlite3 

con = sqlite3.connect("books.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS Authors(
id BIGINT PRIMARY KEY NOT NULL,
first_name VARCHAR (50) NOT NULL,
last_name VARCHAR (50) NULL, 
birth_year INT NOT NULL,
death_year INT NULL, 
bio TEXT NULL ) """) 

cur.execute("""CREATE TABLE IF NOT EXISTS Books(
id BIGINT PRIMARY KEY NOT NULL,
title VARCHAR (255) NOT NULL,
published_date INT NOT NULL, 
author_id BIGINT NOT NULL, 
FOREIGN KEY (author_id) REFERENCES Authors (id)) """) 

authors = [
    (1, "Мишель","Фуко",1926, 1984,"французский философ"),
    (2, "Лев","Толстой",1828, 1910,"русский писатель, отлучен от православной церкви"),
    (3, "Антон","Чехов",1860, 1904,"русский прозаик, гений драматургии"),
    (4, "Ханна","Арендт",1906, 1975,"политический философ"),
    (5, "Карл","Маркс",1818, 1883,"немецкий философ, экономист")
]

books = [
    (1, "Надзирать и наказывать: Рождение тюрьмы", 1975, 1),
    (2, "История сексуальности", 1976, 1),
    (3, "Слова и вещи", 1966, 1),
    (4, "Война и мир", 1867, 2),
    (5, "Истоки тоталитаризма", 1958, 4),
    (6, "Дядя Ваня", 1896, 3),
    (7, "Капитал", 1867, 5),
    (8, "Вишневый сад", 1904,3),
    (9, "Анна Каренина", 1878, 2),
    (10, "История безумия в классическую эпоху", 1961, 1)
]
cur.executemany(
"INSERT OR IGNORE INTO Authors VALUES(?, ?, ?, ?, ?, ?);",
authors)
cur.executemany(
"INSERT OR IGNORE INTO Books VALUES(?, ?, ?, ?);",
books)
con.commit()


#задание2

def show_books():
    results_books = cur.execute("""
SELECT * FROM Books;
""")
    for result in results_books:
        print(result)

def show_authors():
    results_authors = cur.execute("""
SELECT * FROM Authors;
""")
    for result in results_authors:
        print(result)

#задание3

def add_book():
    book_id = int(input("id книги: "))
    title = input("Название: ")
    published_date = int(input("Год публикации: "))
    author_id = int(input("id автора: "))

    cur.execute(
        "INSERT INTO Books (id, title, published_date, author_id) VALUES (?, ?, ?, ?)",
        (book_id, title, published_date, author_id))
    con.commit()
    print("Книга добавлена")

def add_author():
    author_id = int(input("id автора: "))
    first_name = input("Имя: ")
    last_name = input("Фамилия (оставить пустое поле, если нет): ")
    birth_year = int(input("Год рождения: "))
    death_year = input("Год смерти (оставить пустое поле, если жив): ")
    bio = input("БИО (оставить пустое поле, если не хочешь писать): ")

    if death_year !="":
        death_year = int(death_year)
    else:
        death_year = None 

    if last_name == "":
        last_name = None

    if bio == "":
        bio = None

    cur.execute(
        "INSERT INTO Authors (id, first_name, last_name, birth_year, death_year, bio) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (author_id, first_name, last_name, birth_year, death_year, bio))
    con.commit()
    print("Автор добавлен")

#задание4

print("Меню программы:")
print("1) Отобразить данные об авторах;")
print("2) Отобразить данные о книгах;")
print("3) Добавить нового автора;")
print("4) Добавить новую книгу;")
choice = int(input("Введите соответствующее число от 1 до 4 для выбора действия: "))

if choice == 1:
    show_authors()
elif choice == 2:
    show_books()
elif choice == 3:
    add_author()
elif choice == 4:
    add_book()
else:
    print("Введено неверное значение")

con.close()
