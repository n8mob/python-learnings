import unittest


class TestDelKeyword(unittest.TestCase):
    def test_deleting_a_string(self):
        data = {
            'foo': 'bar',
            'bar': 'baz'
        }

        del data['bar']

        self.assertNotIn('bar', data)
        self.assertIn('foo', data)
        self.assertEqual('bar', data['foo'])

    def test_deleting_a_float(self):
        data = {
            'foo': 3.14,
            'bar': 'baz'
        }

        del data['foo']
        # this is what I thought I saw
        # but apparently it is wrong.
        # self.assertIn('foo', data)
        self.assertNotIn('foo', data)
        # self.assertEqual(0.0, data['foo'])
        # it makes sense, we "deleted" 'foo'...
        # I'll have to look at the other code.
        # it's probably some side effect.
