import unittest
import warnings

import numpy as np
import pandas as pd

from app import FEATURE_NAMES
from app import load_model


TEST_VALUES = [30000, 0, 100000, 360, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]


class FeatureNameWarningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_dataframe_with_feature_names_predicts_without_warnings(self):
        features = pd.DataFrame([TEST_VALUES], columns=FEATURE_NAMES)

        with warnings.catch_warnings():
            warnings.simplefilter("error", UserWarning)
            predictions = self.model.predict(features)
            probabilities = self.model.predict_proba(features)

        self.assertEqual(predictions.shape, (1,))
        self.assertEqual(probabilities.shape, (1, 2))

    def test_array_without_feature_names_warns(self):
        features = np.array(TEST_VALUES).reshape(1, -1)

        with self.assertWarns(UserWarning):
            self.model.predict(features)


if __name__ == "__main__":
    unittest.main()
