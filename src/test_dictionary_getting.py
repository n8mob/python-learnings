import unittest

class TestDictionaryGetting(unittest.TestCase):
    def test_when_key_is_missing_get_by_index_raises(self):
        unit_under_test: dict = {}
        self.assertRaises(KeyError, lambda: unit_under_test['foo'])

    def test_when_key_is_missing_get_by_method_returns_none(self):
        unit_under_test = {}
        actual = unit_under_test.get('foo')
        self.assertIsNone(actual)

    def test_when_key_is_missing_get_with_default_returns_default(self):
        unit_under_test = {}
        should_be_some = unit_under_test.get('foo', 'some')
        self.assertEqual('some', should_be_some)

    def test_or_coercion(self):
        unit_under_test = {}
        should_be_none = unit_under_test.get('foo')
        should_be_empty_string = should_be_none or ''
        self.assertEqual('', should_be_empty_string)


