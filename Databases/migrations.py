import sqlite3

connection = sqlite3.connect('Databases/database.db')
cursor = connection.cursor()

cursor.execute('DROP TABLE IF EXISTS Users')
user_table_creation = """
    CREATE TABLE Users (
        id VARCHAR(255) NOT NULL,
        name VARCHAR(255) NOT NULL,
        points INT NOT NULL DEFAULT 0
    );
"""

cursor.execute(user_table_creation)
connection.close()