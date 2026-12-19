from pathlib import Path

from app_model.db import Database
from app_model.records import Records
from app_model.schema import User_Table
from app_model.users import User_information
r1 = Records()
table_1= User_Table()
db3 = Database()
user1 = User_information()


DATA_FOLDER = Path(__file__).parent/ "DATA"

if __name__ == "__main__":
    conn = db3.connect_database()
    table_1.create_user_table(conn)

    csv_file = DATA_FOLDER / "raw.csv"
    if csv_file.exists():
        r1.load_csv(conn,csv_file)
        print(f"Loaded{r1.count_records(conn)}rows into the records table")
    else:
        print("DATA/raw.csv not found - run fetch_data.py first")

    moved = user1.migrate_users_file(conn,DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users into users table.")
    conn.close()