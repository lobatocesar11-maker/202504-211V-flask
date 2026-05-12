import sqlite3

connection = sqlite3.connect("basedatos.db")

with open("schema.sql", "w") as f:
    f.write("""
DROP TABLE IF EXISTS posts;
DROP TABLE IF EXISTS User;

CREATE TABLE posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    title TEXT NOT NULL,
    content TEXT NOT NULL
);

CREATE TABLE User (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);
""")

with open("schema.sql", "r") as f:
    connection.executescript(f.read())


def insert_data(title, content):
    connection = sqlite3.connect("basedatos.db")
    cur = connection.cursor()

    cur.execute("INSERT INTO posts (title, content) VALUES (?, ?)", (title, content))
    connection.commit()
    connection.close()


insert_data("primer post", "content del primer post")
insert_data("primer post", "content del primer post")


def insert_user(username, email, password):
    connection = sqlite3.connect("basedatos.db")
    cur = connection.cursor()

    cur.execute(
        "INSERT INTO User (username, email, password) VALUES (?, ?, ?)",
        (username, email, password),
    )
    connection.commit()
    connection.close()


insert_user("admin", "admin@example.com", "admin123")
