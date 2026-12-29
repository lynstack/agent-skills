from parser.parser import parse


def test_parse():
    assert parse("2 x tea @ 3.50") == (2, "tea", 3.5)
