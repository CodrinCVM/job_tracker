import sqlite3

def make_connection():
    connection = sqlite3.connect('job_tracker.db')
    cursor = connection.cursor()
    return connection, cursor

def create_table(connection, cursor):
    command = """CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT, job_title TEXT,
    application_date TEXT,
    status TEXT,
    job_link TEXT,
    notes TEXT
    )"""
    cursor.execute(command)
    connection.commit()

connection, cursor = make_connection()
create_table(connection, cursor)


def add_applications(connection, cursor, company_name, job_title, application_date, status, job_link, notes):
    command = """
    INSERT INTO applications (company_name, job_title, application_date, status, job_link, notes)
    VALUES (?, ?, ?, ?, ?, ?)
    """
    cursor.execute(command, (company_name, job_title, application_date, status, job_link, notes))
    connection.commit()

def view_applications(cursor):
    command = """SELECT * FROM applications"""
    cursor.execute(command)
    applications = cursor.fetchall()
    for application in applications:
        print(application)

def update_status(connection, cursor, application_id, new_status):
    command = """ UPDATE applications
    SET status = ?
    WHERE id = ?
    """
    cursor.execute(command, (new_status, application_id))
    connection.commit()

def delete_application(connection, cursor, application_id):
    command = """
    DELETE FROM applications
    WHERE id = ?
    """
    cursor.execute(command, (application_id,))
    connection.commit()

while True:
    print("1. Add application")
    print("2. View applications")
    print("3. Update status")
    print("4. Delete application")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        company_name = input("Enter company name: ")
        job_title = input("Enter job title: ")
        application_date = input("Enter application date: ")
        status = input("Enter status: ")
        job_link = input("Enter job link: ")
        notes = input("Enter notes: ")
        add_applications(connection, cursor, company_name, job_title, application_date, status, job_link, notes)
        print("Application added successfully.")
    elif choice == "2":
        view_applications(cursor)
    elif choice == "3":
        application_id = int(input("Enter application ID: "))
        new_status = input("Enter new status: ")

        update_status(connection, cursor, application_id, new_status)
        print("Status updated successfully.")   
    elif choice == "4":
        application_id = int(input("Enter application ID to delete: "))

        delete_application(connection, cursor, application_id)
        print("Application deleted successfully.")
    elif choice == "5":
        print("Goodbye")
        break
    else:
        print("Invalid option!")