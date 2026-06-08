from greet import hello, shout


def test_hello():
    assert hello("World") == "Hello, World!"


def test_hello_uses_name():
    assert hello("Sam") == "Hello, Sam!"


def test_shout_uppercases_and_adds_bang():
    assert shout("hi") == "HI!"


def test_shout_already_uppercase():
    assert shout("WOW") == "WOW!"
