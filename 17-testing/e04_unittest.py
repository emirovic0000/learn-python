import io
import unittest


def add(a, b):
    return a + b


class TestAdd(unittest.TestCase):
    def test_typical(self):
        self.assertEqual(add(2, 3), 5)

    def test_zero(self):
        self.assertEqual(add(0, -3), -3)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAdd)
    result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
    print("OK" if result.wasSuccessful() else "FAIL", result.testsRun)
