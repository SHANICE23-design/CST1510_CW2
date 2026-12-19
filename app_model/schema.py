
class User_Table:
    """this method is used to create a table only when an object calls it"""
    def create_user_table(self,conn):
        """Create the users table if it is not there yet"""
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id             INTEGER PRIMARY KEY AUTOINCREMENT,
                username       TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash  TEXT NOT NULL,
                role           TEXT DEFAULT 'user'
            )
    """)
        conn.commit()