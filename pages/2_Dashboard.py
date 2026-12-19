import streamlit as st

from app_model.db import Database
from app_model.records import Records
from app_model.session import Login_information

r1 = Records()
db_2 = Database()
user5 = Login_information()


st.set_page_config(page_title="Dashboard",layout="wide")
user5.require_login()

st.title("Data")
conn = db_2.connect_database()
df = r1.get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty.Run 'python load_data.py'in the terminal")
    st.stop()

text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]
place_mag = df.groupby("place")["mag"].mean()


category = st.sidebar.selectbox("Group by (text column)",text_columns)
value = st.sidebar.selectbox("Measure (number column)",number_columns)

choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values",choices,default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

c1,c2,c3,c4 = st.columns(4)
c1.metric("Rows",len(df))
c2.metric(f"Average {value}",round(df[value].mean(),2))
c3.metric(f"Highest {value}",df[value].max())
c4.metric(f"Lowest {value}",df[value].min())

left,right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

st.subheader(f"Every row : {value}")
st.line_chart(df[value].reset_index(drop=True))

st.subheader("Location vs magnitude for top 10 highest countries")
top_countries = place_mag.sort_values(ascending=False).head(10)

st.line_chart(top_countries)


