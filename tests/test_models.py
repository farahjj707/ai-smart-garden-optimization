import random
import unittest
from perceptron import Perceptron, validate_data
from sa import distance, calcCost, SA

class ModelsTest(unittest.TestCase):
    def test_validation_and_training(self):
        random.seed(17)
        rows = [(1, 0, 0, 1), (-1, 0, 0, 0)] * 12
        model = Perceptron()
        result = model.train(rows, 1, 100)
        self.assertGreater(result["epochs"], 0)
        self.assertEqual(model.predict(1,0,0), 1)
        self.assertEqual(model.predict(-1,0,0), 0)
        for invalid in ([], [(1, 2, 3, 2)]*2, [(1, 2, 3)]*2):
            with self.assertRaises(ValueError): validate_data(invalid)
    def test_route_cost_and_single_selection(self):
        random.seed(8)
        a = {"id":0,"x":0,"y":0,"needs_water":1}
        b = {"id":1,"x":3,"y":4,"needs_water":0}
        self.assertEqual(distance(a,b),5)
        self.assertEqual(calcCost([a],[a,b]),0)
        self.assertEqual(calcCost([b],[a,b]),2)
        best,cost,history = SA([b],[a,b],30,0.8)
        self.assertEqual(len(best),1)
        self.assertLessEqual(cost,2)
        self.assertTrue(history)
        with self.assertRaises(ValueError): SA([a],[a,b],30,1)
if __name__ == "__main__": unittest.main()
