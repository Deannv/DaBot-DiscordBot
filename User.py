import sqlite3

class User:
    cursor = None
    
    def __init__(self, id='0', name='Guest'):
        con = sqlite3.connect('storage/users.db')
        self._name = name
        self._id = id
        self.cursor = con.cursor()
        
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        print(f'[ INFO ] Modifying name: {self._name} -> {value}')
        self._name = value
        
    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, value):
        print('[ INFO ] Modifying ID')
        self._id = value
        
    def register(id, name):
        pass