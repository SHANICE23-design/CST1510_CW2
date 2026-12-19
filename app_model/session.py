import streamlit as st


class Login_information:
    """This methods are used during the login and logout that is done by a user"""
    def init_session(self):
        """Make sure the trhe login values exist"""
        if "logged_in" not in st.session_state:
            st.session_state["logged_in"] = False
            st.session_state["username"] = "" 
            st.session_state["role"] = ""

    def log_in(self,username,role):
        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.session_state["role"] = role

    def log_out(self):
        st.session_state["logged_in"] = False
        st.session_state["username"] = "" 
        st.session_state["role"] = ""

    def require_login(self):
        """Put this at the top of every page that needs a login.Logged out?The page stops here."""
        self.init_session()
        if not st.session_state["logged_in"]:
            st.warning("Please log in first: got to the Home page.")
            st.stop()
        st.sidebar.write(f"Logged in as **{st.session_state['username']}***")