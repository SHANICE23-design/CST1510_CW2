import pandas as pd

TABLE = "records"


class Records:
    """The methods are used to be able to access our csv file and be able to read it in sql as well as
     update or delete the records.
       """
    def load_csv(self,conn,csv_path):
        """Copy a csv file into the records table (replacing what was there)Returns the number of rows"""
        df = pd.read_csv(csv_path)
        df.to_sql(TABLE,conn,if_exists="replace", index=False)
        return len(df)

    def get_columns(self,conn):
        """The column names of the records table."""
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
        return [column[0] for column in cur.description]

    def get_all_records(self,conn):
        """Every row, as a table, with a row_id column at the front"""
        return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}",conn)

    def count_records(self,conn):
        cur = conn.cursor()
        cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
        return cur.fetchone()[0]


    def _check_column(self,conn,column):
        """A ? can protect a value but not a column NAME, so names are checked against the real list."""
        if column not in self.get_columns(conn):
            raise ValueError(f"Unkown column: {column}")

    def search_records(self,conn,column,text):
        """Rows where a column contains some text."""
        self._check_column(conn,column)
        sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"
        return pd.read_sql(sql,conn,params=(f"%{text}%",))

    def add_record(self,conn,values):
        """INSERT one row.'values' is a dictionary {column : value}."""
        for column in values:
            self._check_column(conn,column)
        names = ",".join(values)
        marks =",".join("?" for _ in values)
        cur = conn.cursor()
        cur.execute(f"INSERT INTO {TABLE}  ({names}) VALUES ({marks})",tuple(values.values()))
        conn.commit()


    def update_record(self,conn,row_id,column,value):
        """UPDATE one value in one row.Returns how many rows changed(0 if the row_id does not exist)."""
        self._check_column(conn,column)
        cur = conn.cursor()
        cur.execute(f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ? ",(value,row_id))
        conn.commit()
        return cur.rowcount

    def delete_record(self,conn,row_id):
        """DELETE one row.Returns how many rows were deleted"""
        cur = conn.cursor()
        cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?",(row_id,))
        conn.commit()
        return cur.rowcount

