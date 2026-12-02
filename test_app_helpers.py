import unittest

import numpy as np

from app import get_class_probability


class ClassProbabilityTests(unittest.TestCase):
    def test_probability_uses_class_label_instead_of_position(self):
        classes = np.array(["Y", "N"])
        probabilities = np.array([0.8, 0.2])

        self.assertEqual(get_class_probability(classes, probabilities, "N"), 0.2)

    def test_missing_class_label_raises_value_error(self):
        classes = np.array(["N", "Y"])
        probabilities = np.array([0.3, 0.7])

        with self.assertRaisesRegex(ValueError, "exactly one model class"):
            get_class_probability(classes, probabilities, "A")

    def test_mismatched_probability_shape_raises_value_error(self):
        classes = np.array(["N", "Y"])
        probabilities = np.array([0.3])

        with self.assertRaisesRegex(ValueError, "matching one-dimensional arrays"):
            get_class_probability(classes, probabilities, "Y")


if __name__ == "__main__":
    unittest.main()
