
from src.naming import snake 

def test_snake_lowercase():
    assert snake("Date Received") == "date_received"

def test_snake_hyphen():
    assert snake("Sub-Product") == "sub_product"

def test_snake_already_snake():
    assert snake("date_received") == "date_received"