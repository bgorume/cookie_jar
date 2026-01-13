import pytest
from jar import Jar

def test_init():
    jar = Jar(10)
    assert jar.capacity == 10
    assert jar.size == 0

def test_deposit():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3

def test_withdraw():
    jar = Jar(5)
    jar.deposit(4)
    jar.withdraw(2)
    assert jar.size == 2

def test_str():          
    jar = Jar(5)
    jar.deposit(2)
    assert str(jar) == "🍪🍪"

def test_exceptions():
    jar = Jar(5)
    with pytest.raises(ValueError):
        jar.deposit(6)
    with pytest.raises(ValueError):
        jar.withdraw(1)



