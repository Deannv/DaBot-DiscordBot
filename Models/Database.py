import sqlite3

class Database:
    cursor: sqlite3.Cursor
    connection: sqlite3.Connection
    database_url = 'Databases/database.db'
        
    def DBConnect(self):
        self.connection = sqlite3.connect(self.database_url)
        self.cursor = self.connection.cursor()
        
    def closeDBConnection(self):
        self.connection.commit()
        self.connection.close()