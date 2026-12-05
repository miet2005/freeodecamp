import unittest
import mean_var_std


class UnitTests(unittest.TestCase):
    def assert_nested_almost_equal(self, actual, expected):
        if isinstance(expected, list):
            self.assertIsInstance(actual, list)
            self.assertEqual(len(actual), len(expected))
            for a, e in zip(actual, expected):
                self.assert_nested_almost_equal(a, e)
        else:
            self.assertAlmostEqual(actual, expected)

    def test_calculate(self):
        actual = mean_var_std.calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        expected = {
            'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
            'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
            'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
            'max': [[6, 7, 8], [2, 5, 8], 8],
            'min': [[0, 1, 2], [0, 3, 6], 0],
            'sum': [[9, 12, 15], [3, 12, 21], 36]
        }
        self.assertEqual(actual.keys(), expected.keys())
        for key in expected:
            self.assert_nested_almost_equal(actual[key], expected[key])

    def test_calculate_second_matrix(self):
        actual = mean_var_std.calculate([2, 6, 2, 8, 4, 0, 1, 5, 7])
        self.assertEqual(actual['max'], [[8, 6, 7], [6, 8, 7], 8])
        self.assertEqual(actual['min'], [[1, 4, 0], [2, 0, 1], 0])
        self.assertEqual(actual['sum'], [[11, 15, 9], [10, 12, 13], 35])

    def test_values_are_lists_not_arrays(self):
        actual = mean_var_std.calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        for value in actual.values():
            self.assertIsInstance(value, list)
            self.assertIsInstance(value[0], list)
            self.assertIsInstance(value[1], list)

    def test_calculate_with_few_digits(self):
        self.assertRaisesRegex(
            ValueError,
            "List must contain nine numbers.",
            mean_var_std.calculate,
            [2, 6, 2, 8, 4, 0, 1]
        )


if __name__ == "__main__":
    unittest.main()