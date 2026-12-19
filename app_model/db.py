import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

class Database:
    """This class allows us to be able to uss the function as a method when someone what to 
    open  or create the database file 
    """
    def connect_database(self,path=DB_PATH) :
        """Open the database file(it is created if it does not exist) and return the connection"""
        path.parent.mkdir(exist_ok=True)
        return sqlite3.connect(path)