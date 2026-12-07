from unittest.mock import Mock,patch

def get_num():
    return 10
def test_mock():
    fake_num=Mock(return_value=50)
    print(fake_num())
    print(get_num())

def get_mail():
    return 100
def test_patch():
    with patch(f"{__name__}.get_mail",return_value=200):
        print(get_mail())
    print(get_mail())
#name -current moudles name