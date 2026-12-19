import streamlit as st
import secrets

from app_model.db import Database
from app_model.schema import User_Table
from app_model.session import Login_information
from app_model.users import User_information
from pathlib import Path
from app_model.records import Records

table_2 = User_Table()
db4 = Database()
s2 = Login_information()
user3 = User_information()
r1 = Records()


st.set_page_config(page_title="CST1510 Data App",layout="wide")
s2.init_session()

conn = db4.connect_database()
table_2.create_user_table(conn)
# Load earthquake data if the records table is empty
data_folder = Path(__file__).parent / "DATA"
csv_file = data_folder / "raw.csv"

cur = conn.cursor()
cur.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table' AND name='records'
""")

if cur.fetchone() is None:
    r1.load_csv(conn, csv_file)
else:
    if r1.count_records(conn) == 0:
        r1.load_csv(conn, csv_file)


st.title("CST1510 Data App")


if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**, **Dashboard**,**Manage** and **Profile**")
    if st.button("Log out"):
        s2.log_out()

        if st.user.get("email"):
            st.logout()
        st.rerun()
else:
    login_tab,register_tab = st.tabs(["Log in","Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password",type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok,message = user3.login_user(conn,username,password)
            if ok:
                user = user3.get_user(conn,username)
                s2.log_in(user[1],user[3])
                st.rerun()
            else:
                st.error(message)

# the google sign in method will be directly uder the login code so that it is inlcuded in the
# login tab and it is an option the user can use instead
       
       
        st.divider()
        st.subheader("Or sign in with Google")

       
        if st.button("Sign in with Google"):
                st.login()
        if st.user.is_logged_in:
            st.success("Google authentication successful!")
            st.write(st.user.get("email"))
        else:
            st.warning("User is not authenticated")

        google_email = st.user.get("email")

        if google_email:
            if st.user.get("email_verified") is True:

                google_email = google_email.strip().lower()

                # Check whether the Google user exists
                user = user3.get_user(conn, google_email)

                if user is None:
                    # Create a new  account
                    temporary_password = secrets.token_urlsafe(32)

                    password_hash = user3.generate_hash(temporary_password)

                    user3.add_user(conn,google_email,password_hash)

                    user = user3.get_user(conn, google_email)

                # Log the user into the application
                s2.log_in(user[1], user[3])
                st.rerun()

            else:
                st.error("Your Google email must be verified.")

            
   

   
    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password(8+ characters)",type="password")
            confirm = st.text_input("Confirm password",type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok,message = user3.register_user(conn,new_name,new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)          