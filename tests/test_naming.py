
from src.naming import snake 

def test_snake_lowercase():
    assert snake("Date Received") == "date_received"

def test_snake_hyphen():
    assert snake("Sub-Product") == "sub_product"

def test_snake_already_snake():
    assert snake("date_received") == "date_received"

def test_snake_question_mark():
    assert snake("Timely response?") == "timely_response"

def test_snake_collapses_special_chars():
    assert snake("  Company (public) / response!! ") == "company_public_response"

def test_snake_keeps_digits():
    assert snake("Address Line 2") == "address_line_2"
