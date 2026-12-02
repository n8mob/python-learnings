import unittest


class TestTupleChaining(unittest.TestCase):
    def test_two_tuples(self):
        a = ('a', )
        self.assertEqual(1, len(a))
        self.assertEqual('a', a[0])

        b = ('b', )

        c = a + b
        self.assertEqual(2, len(c))
        self.assertEqual('a', c[0])
        self.assertEqual('b', c[1])


    def test_tuple_concatenation(self):
        a = ('a', )
        b = a + ('b', )
        c = a + b
        self.assertEqual(3, len(c))
        self.assertEqual('a', c[0])
        self.assertEqual('a', c[1])
        self.assertEqual(('a', 'a', 'b'), c)

    def test_tuple_composition(self):
        a = ('a', )
        b = ('b', a)
        c = ('c', b)

        self.assertEqual(2, len(c))
        self.assertEqual('c', c[0])
        self.assertEqual(('b', ('a', )), c[1])

    def test_tuple_plus_str_not_defined(self):
        a = ('a', )
        b = ('b', )

        c = ('c', ) + a + b
        self.assertEqual(('c', 'a', 'b'), c, 'concatenation works! (for tuples)')

        with self.assertRaises(TypeError) as cm:
            _ = c + 'd'
            self.fail('Should have raised TypeError')

        self.assertIs(type(cm.exception), TypeError)
        actual = str(cm.exception)
        self.assertIn('not "str"', actual)
        self.assertIn('tuple', actual)

    def test_exact_exception_type(self):
        """Troubleshooting exception handling within `unittest.TestCase`

        I was mixing `self.assertRaises(...)` with `try: ... except: ...`

        I became confuse.
        """
        with self.assertRaises(Exception) as cm:
            # get index of `1`
            # not in there, should raise ValueError
            ().index(1)
        self.assertIs(type(cm.exception), ValueError)
        self.assertIsNot(type(cm.exception), Exception)

    def test_another_exact_exception_type(self):
        with self.assertRaises(Exception) as cm:
            # out of bounds exception
            _ = [1, 2][2]
        self.assertIs(type(cm.exception), IndexError, 'expecting index error')
        self.assertIsNot(type(cm.exception), ValueError)