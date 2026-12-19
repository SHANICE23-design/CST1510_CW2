import pandas as pd 
import streamlit as st

from app_model.db import Database
from app_model.records import Records
from app_model.session import Login_information
r1 = Records()
db_3 = Database()
user4 = Login_information()



st.set_page_config(page_title="Manage",layout="wide")
user4.require_login()

st.title("Manage the data")
conn = db_3.connect_database()

df = r1.get_all_records(conn)
if df.empty:
    st.info("The database is empty.Run 'python load_data.py' in the terminal first")
    st.stop()

columns = r1.get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab,edit_tab,delete_tab = st.tabs(["Add a row","Edit a value","Delete a row"])

with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column,value=0.0)
            else:
                values[column]= st.text_input(column)
        if st.form_submit_button("Add row"):
            r1.add_record(conn,values)
            st.success("Row added.")

with edit_tab:
    row_id = st.number_input("row_id (shown on Data page)",min_value=1,step=1,key="edit_id")
    column = st.selectbox("Column to change",column,key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value",value=0.0,key="edit_number")
    else:
        new_value = st.text_input("New value",key="edit_text")
    if st.button("Save change"):
        if r1.update_record(conn,int(row_id),column,new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id")

with delete_tab:
    delete_id = st.number_input("row_id of the row to delete",min_value=1,step=1,key="delete_id")
    sure = st.checkbox("Yes,delete it for good")
    if st.button("Delete row",disabled=not sure):
        if r1.delete_record(conn,int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that is.")

conn.close()
