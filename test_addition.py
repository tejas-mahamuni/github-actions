from addition import add

def test_add():
    assert add(5,5) == 10
    assert add(7,7) == 14
    assert add(0,0) == 0
    assert add(-9,-8) == -17