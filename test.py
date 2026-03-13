# test_legacy_app.py - Pytest file
from legacy_app import calculate_total, get_user_sql

def test_calculate_total():
    # If the AI successfully modernizes the Python 2 syntax, this test will pass!
    assert calculate_total([10, 20, 30]) == 60

def test_get_user_sql():
    assert get_user_sql(5) == "SELECT * FROM users WHERE id = 5"