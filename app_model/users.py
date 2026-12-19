import sqlite3
import bcrypt



class User_information:
    """the methods are used to be able to hash passwords,register users as well as updating or deleting
    a user.
    """
    def generate_hash(self,password):
        """Turn a password into a bcrypt hash (returned as text)."""
        byte_password = password.encode("utf-8")
        salt= bcrypt.gensalt()
        hashed = bcrypt.hashpw(byte_password,salt)
        return hashed.decode("utf-8")

    def is_valid_hash(self,password,hashed):
        """True if the password matches the stored hash"""
        return bcrypt.checkpw(password.encode("utf-8"),hashed.encode("utf-8"))


    def add_user(self,conn,username,password_hash,role="user"):
        """INSERT one user.Raises sqlite3.IntegrityError if the username is taken"""
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username,password_hash,role) VALUES (?,?,?)",
            (username,password_hash,role)
        )
        conn.commit()

    def get_user(self,conn,username):
        """SELECT one user: (id,username,password_hash,role) or None"""
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?",(username,))
        return cur.fetchone()

    def get_all_users(self,conn):
        """SELECT every user"""
        cur = conn.cursor()
        cur.execute("SELECT * FROM users")
        return cur.fetchall()

    def update_role(self,conn,username,new_role):
        """UPDATE one user's role"""
        cur = conn.cursor()
        cur.execute("UPDATE users SER role = ? WHERE username = ?",(new_role,username))
        conn.commit()

    def delete_user(self,conn,username):
        """DELETE one user(Without the WHERE it would delete everybody)"""
        cur = conn.cursor()
        cur.execute("DELETE FROM users WHERE username = ?",(username,))
        conn.commit()

    def register_user(self,conn,username,password):
        """Add a  new user.Returns (True or False,a message)"""
        username = username.strip()
        if username == "":
            return False,"Username cannot be empty"
        if len(password) < 8:
            return False, "Password must be at least 8 characters."
        try:
            self.add_user(conn,username,self.generate_hash(password))
        except sqlite3.IntegrityError:
            return False, "That usernam is already taken"
        return True ,"Registered.You can log in now."

    def login_user(self,conn,username,password):
        """Check a username and password.Retyrns (True or False,a message)"""
        user = self.get_user(conn,username.strip())
        if user is not None and self.is_valid_hash(password,user[2]):
            return True,"Welcome back!"
        return False, "Wrong username or password."

    def migrate_users_file(self,conn,path):
        """Copy the users from the Week 9 users,txt into the database.Returns how many were added"""
        if not path.exists():
            return 0
        added = 0
        with open(path,"r") as file:
            for line in file:
                name,password_hash = line.strip().split(",",1)
                if self.get_user(conn,name) is None:
                    self.add_user(conn,name,password_hash)
                    added += 1
        return added