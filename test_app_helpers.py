import unittest
from types import SimpleNamespace

import numpy as np

from app import FEATURE_NAMES
from app import LOAN_TERMS
from app import get_class_probability
from app import encode_categorical_features
from app import validate_inputs
from app import validate_model_features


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


class InputValidationTests(unittest.TestCase):
    def test_rejects_negative_and_non_finite_amounts(self):
        invalid_inputs = (
            (-1, 30000, 100000, 360),
            (30000, -1, 100000, 360),
            (float("nan"), 5000, 100000, 360),
            (5000, float("inf"), 100000, 360),
            (5000, 0, float("nan"), 360),
        )

        for inputs in invalid_inputs:
            with self.subTest(inputs=inputs):
                self.assertFalse(validate_inputs(*inputs)[0])

    def test_rejects_values_above_supported_range(self):
        self.assertFalse(validate_inputs(1000001, 0, 100000, 360)[0])
        self.assertFalse(validate_inputs(30000, 0, 1000001, 360)[0])

    def test_accepts_valid_boundary_values(self):
        self.assertEqual(validate_inputs(0, 500, 1, 60), (True, ""))

    def test_only_supported_loan_terms_are_accepted(self):
        for term in LOAN_TERMS:
            with self.subTest(term=term):
                self.assertTrue(validate_inputs(5000, 0, 100000, term)[0])

        self.assertFalse(validate_inputs(5000, 0, 100000, 90)[0])


class CategoricalEncodingTests(unittest.TestCase):
    def test_rejects_unknown_value_in_each_category(self):
        valid_values = ["Female", "No", "0", "Graduate", "No", "Urban"]
        category_names = (
            "gender",
            "marital status",
            "dependents",
            "education",
            "employment status",
            "property area",
        )

        for index, category_name in enumerate(category_names):
            invalid_values = valid_values.copy()
            invalid_values[index] = "Unknown"
            with self.subTest(category=category_name):
                with self.assertRaisesRegex(ValueError, f"Invalid {category_name}"):
                    encode_categorical_features(*invalid_values)


class ModelFeatureValidationTests(unittest.TestCase):
    def test_accepts_expected_model_feature_schema(self):
        model = SimpleNamespace(
            n_features_in_=len(FEATURE_NAMES),
            feature_names_in_=np.array(FEATURE_NAMES),
        )

        validate_model_features(model)

    def test_rejects_wrong_feature_count(self):
        model = SimpleNamespace(
            n_features_in_=len(FEATURE_NAMES) + 1,
            feature_names_in_=np.array(FEATURE_NAMES),
        )

        with self.assertRaisesRegex(ValueError, "must expect"):
            validate_model_features(model)

    def test_rejects_wrong_feature_order_even_when_count_matches(self):
        wrong_order = FEATURE_NAMES.copy()
        wrong_order[0], wrong_order[1] = wrong_order[1], wrong_order[0]
        model = SimpleNamespace(
            n_features_in_=len(FEATURE_NAMES),
            feature_names_in_=np.array(wrong_order),
        )

        with self.assertRaisesRegex(ValueError, "names or order"):
            validate_model_features(model)

    def test_requires_named_features(self):
        model = SimpleNamespace(n_features_in_=len(FEATURE_NAMES))

        with self.assertRaisesRegex(ValueError, "include feature names"):
            validate_model_features(model)


if __name__ == "__main__":
    unittest.main()
