import pandas as pd


from app_model.ai import AI_model
from app_model.db import  Database
from app_model.records import Records
from app_model.schema import User_Table
from app_model.users import User_information
ai2 = AI_model()
db03 = Database()
r02 = Records()
user_01 = User_Table()
user03 = User_information()

def make_db(tmp_path):
    """A fresh, empty database in a temporary folder for each test."""
    conn = db03.connect_database(tmp_path / "test.db")
    user_01.create_user_table(conn)
    return conn


def make_records(tmp_path):
    conn = make_db(tmp_path)
    pd.DataFrame({"name": ["a", "b"], "score": [1.0, 2.0]}).to_sql("records", conn, index=False)
    return conn

def test_register_then_login(tmp_path):
    conn = make_db(tmp_path)
    assert user03.register_user(conn, "anna", "longenough1")[0] is True
    assert user03.login_user(conn, "anna", "longenough1")[0] is True


def test_wrong_password_is_refused(tmp_path):
    conn = make_db(tmp_path)
    user03.register_user(conn, "anna", "longenough1")
    assert user03.login_user(conn, "anna", "not-the-password")[0] is False


def test_duplicate_username_is_refused(tmp_path):
    conn = make_db(tmp_path)
    user03.register_user(conn, "anna", "longenough1")
    assert user03.register_user(conn, "ANNA", "longenough1")[0] is False


def test_password_is_not_stored_as_plain_text(tmp_path):
    conn = make_db(tmp_path)
    user03.register_user(conn, "anna", "longenough1")
    assert "longenough1" not in user03.get_user(conn, "anna")[2]


# ---- data ----------------------------------------------------------------------
def test_add_update_delete(tmp_path):
    conn = make_records(tmp_path)
    r02.add_record(conn, {"name": "c", "score": 3.0})
    assert r02.count_records(conn) == 3
    r02.update_record(conn, 1, "score", 9.0)
    assert r02.get_all_records(conn).iloc[0]["score"] == 9.0
    r02.delete_record(conn, 1)
    assert r02.count_records(conn) == 2


def test_search_finds_a_known_row(tmp_path):
    conn = make_records(tmp_path)
    assert len(r02.search_records(conn, "name", "a")) == 1


def test_unknown_column_is_blocked(tmp_path):
    conn = make_records(tmp_path)
    try:
        r02.search_records(conn, "score; DROP TABLE records", "x")
        assert False, "should have raised an error"
    except ValueError:
        pass


# ---- AI (no network: a fake client stands in) -----------------------------------

class FakeClient:
    """Pretends to be the AI client and remembers what it was sent."""

    def __init__(self):
        self.sent = None
        self.chat = self
        self.completions = self

    def create(self, **kwargs):
        self.sent = kwargs["messages"]
        message = type("Message", (), {"content": "fake answer"})()
        choice = type("Choice", (), {"message": message})()
        return type("Response", (), {"choices": [choice]})()


def test_summary_mentions_rows_and_columns():
    text = ai2.build_data_summary(pd.DataFrame({"x": [1, 2, 3]}))
    assert "3 rows" in text and "x" in text


def test_summary_counts_the_categories():
    text = ai2.build_data_summary(pd.DataFrame({"kind": ["cat", "cat", "dog"]}))
    assert "cat: 2" in text and "dog: 1" in text


def test_ask_ai_sends_the_question_and_returns_the_answer():
    client = FakeClient()
    answer = ai2.ask_ai("How many rows?", pd.DataFrame({"x": [1, 2]}), client=client)
    assert answer == "fake answer"
    assert client.sent[-1] == {"role": "user", "content": "How many rows?"}


def test_ask_ai_without_a_key_does_not_crash():
    assert "No API key" in ai2.ask_ai("hi", pd.DataFrame({"x": [1]}))
