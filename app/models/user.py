from app.database import get_db_connection


def serialize_user(user):
    return {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"],
        "password": user["password"],
    }


def get_all_users():
    db = get_db_connection()
    return db.execute("SELECT * FROM User;").fetchall()


def get_user_by_id(user_id):
    db = get_db_connection()
    return db.execute("SELECT * FROM User WHERE id = ?", (user_id,)).fetchone()


def create_user(username, email, password):
    db = get_db_connection()
    cursor = db.execute(
        "INSERT INTO User (username, email, password) VALUES (?, ?, ?)",
        (username, email, password),
    )
    db.commit()
    return get_user_by_id(cursor.lastrowid)


def update_user(user_id, username, email, password):
    db = get_db_connection()
    db.execute(
        """
        UPDATE User
        SET username = ?, email = ?, password = ?
        WHERE id = ?
        """,
        (username, email, password, user_id),
    )
    db.commit()
    return get_user_by_id(user_id)


def delete_user(user_id):
    db = get_db_connection()
    db.execute("DELETE FROM User WHERE id = ?", (user_id,))
    db.commit()
