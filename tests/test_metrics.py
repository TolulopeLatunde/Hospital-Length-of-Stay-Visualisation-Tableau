import unittest
from analyse_predictions import summarise

class MetricsTest(unittest.TestCase):
    def test_metrics(self):
        result = summarise([{"actual":4,"predicted":2},{"actual":2,"predicted":4}])
        self.assertEqual(result, {"count":2,"mae":2,"rmse":2,"mean_residual":0,"underprediction_rate":.5})
    def test_empty(self):
        with self.assertRaises(ValueError):
            summarise([])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            summarise([{"actual":"nan","predicted":2}])
