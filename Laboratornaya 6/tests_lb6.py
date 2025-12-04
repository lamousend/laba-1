import pytest
from lb6 import *

testik = "test_purchases_temp.txt"

def write_test_file(content):
    with open(testik, 'w', encoding='utf-8') as f:
        f.write(content)

def test_read_purchases_valid():
    write_test_file("""2025-09-01;food;Milk;1.20;2
2025-09-02;transport;Bus;1.50;4""")
    purchases = read_purchases(testik)
    assert len(purchases) == 2
    assert purchases[0]['name'] == 'Milk'

def test_read_purchases_skips_invalid():
    write_test_file("""2025-09-01;food;Milk;1.20;2
bad line
2025-09-01;food;No price;;2""")
    purchases = read_purchases(testik)
    assert len(purchases) == 1

def test_count_errors():
    write_test_file("""2025-09-01;food;Milk;1.20;2

bad""")
    errors = count_errors(testik)
    assert errors == 2

def test_total_spent():
    purchases = [{'price': 2.0, 'qty': 3}, {'price': 1.0, 'qty': 1}]
    assert total_spent(purchases) == 7.0

def test_spent_by_category():
    purchases = [{'category': 'food', 'price': 2, 'qty': 1}]
    assert spent_by_category(purchases) == {'food': 2.0}

def test_top_n_expensive():
    purchases = [
        {'name': 'A', 'price': 10, 'qty': 1},
        {'name': 'B', 'price': 5, 'qty': 3}
    ]
    top = top_n_expensive(purchases, 1)
    assert top[0]['name'] == 'B'