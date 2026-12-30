import sqlite3
import sys

connection = sqlite3.connect("app.db")

try:
    with open('seed_data.sql','r') as file:
        script=file.read()

    connection.executescript(script)
    connection.commit()

except Exception as e:
    connection.rollback()
    print(f"Seeding failed:{e}. Check the seeding.py file and/or seed_data.sql file.")
    sys.exit(1)

finally:
    connection.close()