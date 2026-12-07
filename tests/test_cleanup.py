import pytest
@pytest.fixture

def sample_data():
    print('Setup started')
    yield[10,20,30]
    print("cleanup started")
def test_sum(sample_data):
    print("test executing")
    assert sum(sample_data)==60