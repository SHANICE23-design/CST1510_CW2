import streamlit as st

from app_model.db import Database
from app_model.records import Records
from app_model.session import Login_information
r1 = Records()
db = Database()
user6 = Login_information()

st.set_page_config(page_title="Data",layout="wide")
user6.require_login()

st.title("Data")
conn = db.connect_database()

try:
    df = r1.get_all_records(conn)
except Exception:
    st.info("The database has no data yet.Run 'python load_data.py' in the terminal first")
    st.stop()

left,right = st.columns([1,2])
search_column = left.selectbox("Search in column",r1.get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = r1.search_records(conn,search_column,search_text)

sort_column = st.selectbox("Sort by",df.columns)
largest_first = st.checkbox("Largest first",value=True)
df = df.sort_values(sort_column,ascending=not largest_first)

st.caption(f"Showing {len(df)} of {r1.count_records(conn)} rows")
st.dataframe(df,hide_index=True)
conn.close()