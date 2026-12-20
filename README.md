<div align="center">

# CST1510 Data App

*Allows user to interact with earthquake table and charts and its for teacher,students**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://cst1510cw2-qe6jmkcvvpnbbuv9mhiwst.streamlit.app/)](https://streamlit.io/)

[Demo Video](https://link-to-video) 

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

The app allows provides secure login feature for the user and the user can view earthquake data including
charts and metrics.The app is for students,teachers and earthquake enthusiasts.It uses the earthquake data set with this url https://earthquake.usgs.gov/fdsnws/event/1/query.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **Profile page** - profile picture,display name,faq,log out
- **AI chat page** – ask questions about the data using *(name the AI service)*
- **External data** – fetched and loaded automatically from *(API / CSV / web)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | *(e.g. OpenAI / Gemini API)* |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/SHANICE23-design/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the profile to see the profile picture,display name and log out.
5. Open the **Chat AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py         # Data dashboard and CRUD
    |----2_Profile.py     #Profile page
│   └── 3_Chat_AI.py      # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

Tsitsi Angel Shanice Murwira · M01123964 · [GitHub](https://github.com/SHANICE23-design/CST1510_CW2.git)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Geography data set:** *https://earthquake.usgs.gov/fdsnws/event/1/query*
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:**ChatGPT Classic (2026) ChatGPT response to Tsitsi Angel Shanice Murwira prompt of asking how to understand the structure in which I should write my technical report and explanation of errors  within the amber guidelines of my university, 17 December 2026**
