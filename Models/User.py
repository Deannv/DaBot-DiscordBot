from Models.Database import Database

class User(Database):
    id: str
    name: str
    points: int
    
    def __init__(self, id:str = '', name:str = '', points: int = 0):
        self.id = id
        self.name = name
        self.points = points
        
    def getByID(self, id: str):
        statement = f"SELECT * FROM Users WHERE id = {id};"
        self.DBConnect()
        self.cursor.execute(statement)
        data = self.cursor.fetchone()
        self.closeDBConnection()
        return data
    
    def store(self, id: str, name: str, points: int):
        statement = f"INSERT INTO Users (id, name, points) values ('{id}', '{name}', {points});"
        self.DBConnect()
        self.cursor.execute(statement) 
        self.closeDBConnection()
        return (id, name, points)