import streamlit as st
from app_model.session import Login_information
s1 = Login_information()


st.set_page_config(page_title="Profile",layout="wide")
s1.require_login()

st.title("Profile")

st.subheader("Profile Picture")

uploaded_image = st.file_uploader("Upload your profile picture", type=["jpg", "jpeg", "png"])
#this function allows the user to be able to upload their profile picture on the page.


display_name = st.text_input("Display Name")
#a user can input any display name that they want

if uploaded_image:
    st.image(uploaded_image, width=150)

col1, col2 = st.columns(2)


with col1:
    st.subheader("Personal Information")
    st.write("Name:", st.user.get("name", "Not available"))


with col2:
    st.subheader("Account Information")
    st.write("Email:", st.user.get("email", "Not available"))
#this allows the user to be able to see that have been looged in if they use their google account to log in.
notifications = st.toggle("Enable Notifications")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Getting Started")

    with st.expander("How do I navigate the dashboard?"):
        st.write("Use the sidebar to navigate between pages.")

    with st.expander("How do I use filters?"):
        st.write("Select your preferred filtering options.")

with col2:
    st.subheader("Understanding Earthquakes")

    with st.expander("What is magnitude?"):
        st.write("Magnitude measures the size of an earthquake.")

    with st.expander("What is earthquake depth?"):
        st.write("Depth describes how far below the Earth's surface an earthquake originates.")
#this allows the user to be able to get answers to questions that they have.
#I had only set 4 questions and answers but you can set as many as you want.
st.divider()

if st.button("Log Out", use_container_width=True):

    if st.user.is_logged_in:
        st.logout()

    else:
        s1.log_out()
        st.rerun()
#this allows the user to be able to log out of the website app.