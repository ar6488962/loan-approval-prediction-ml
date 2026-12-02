import unittest

from app import apply_business_rules
from app import create_feature_vector
from app import encode_categorical_features
from app import load_model


class LoanApprovalLogicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_bad_credit_overrides_model_approval(self):
        prediction, reason, _ = apply_business_rules(
            "Y", 1000, 0, 100000, 360, 0
        )

        self.assertEqual(prediction, "N")
        self.assertEqual(reason, "Bad/No credit history")

    def test_reasonable_good_credit_application_is_approved(self):
        categorical_features = encode_categorical_features(
            "Male", "No", "0", "Graduate", "No", "Urban"
        )
        features = create_feature_vector(
            30000, 0, 100000, 360, 1, categorical_features
        )
        raw_prediction = self.model.predict(features)[0]

        prediction, reason, _ = apply_business_rules(
            raw_prediction, 30000, 0, 100000, 360, 1
        )

        self.assertEqual(prediction, "Y")
        self.assertEqual(reason, "")


if __name__ == "__main__":
    unittest.main()
