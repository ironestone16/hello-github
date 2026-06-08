from greet import hello


def test_hello():
    assert hello("World") == "Hello, World!"


def test_hello_uses_name():
    assert hello("Sam") == "Hello, Sam!"
