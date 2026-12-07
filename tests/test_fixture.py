import pytest

@pytest.fixture
def numbers():
    return[10,20,30]
def test_sum(numbers):
    assert sum(numbers)==60
def test_length(numbers):
    assert len(numbers)==3