import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="appuser",
    password="StrongPass123!",
    database="user_db"
)

cursor = db.cursor()

def add_user(name, email):
    query = "INSERT INTO users (name, email) VALUES (%s, %s)"
    cursor.execute(query, (name, email))
    db.commit()
    print("User added!")

def view_users():
    cursor.execute("SELECT * FROM users")
    for user in cursor.fetchall():
        print(user)

def delete_user(user_id):
    query = "DELETE FROM users WHERE id = %s"
    cursor.execute(query, (user_id,))
    db.commit()
    print("User deleted!")

def update_user(user_id, name, email):
    query = "UPDATE users SET name = %s, email = %s WHERE id = %s"
    cursor.execute(query, (name, email, user-id))
    db.commit()
    print("User update!")

try:
    cursor.execute(query, values)
    db.commit()
except Exception as e:
    print("Error", e)

while True:
    print("\n1. Add User")
    print("2. View User")
    print("3. Delete User")
    print("4. Update User")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        add_user(name, email)

    if name == "" or email == "":
        print("Fields cannot be empty!")

    if "@" not in email:
        print("Invalid email")

    elif choice == "2":
        view_users()

    elif choice == "3":
        user_id = input("Enter user ID to delete: ")
        delete_user(user_id)

    elif choice == "4":
        user_id = input("Enter user ID to update: ")
        name = input("New name: ")
        email = input("New email: ")
        update_user(user_id, name, email)

    elif choice == "5":
        break


