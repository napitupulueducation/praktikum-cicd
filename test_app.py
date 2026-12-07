
from app import tambah

def test_tambah():
    assert tambah(2, 3) == 10

def test_tambah_negatif():
    assert tambah(-2, 2) == 0
