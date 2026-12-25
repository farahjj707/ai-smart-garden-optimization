import random
import math
from openpyxl import load_workbook

def step(x):
    return 1 if x >= 0 else 0


def load_excel(file_path):
    """Load four finite numeric columns; an optional header is allowed."""
    with_workbook = load_workbook(file_path, read_only=True, data_only=True)
    try:
        rows = [list(row) for row in with_workbook.active.iter_rows(values_only=True)
                if any(value is not None for value in row)]
    finally:
        with_workbook.close()
    if rows and isinstance(rows[0][0], str):
        try:
            float(rows[0][0])
        except ValueError:
            rows.pop(0)
    return validate_data(rows)

def validate_data(rows):
    data = []
    for row in rows:
        if len(row) != 4:
            raise ValueError("Each row must have 3 features and one label.")
        try:
            values = tuple(float(v) for v in row)
        except (TypeError, ValueError):
            raise ValueError("Dataset must contain numeric values.") from None
        if not all(math.isfinite(v) for v in values) or values[3] not in (0, 1):
            raise ValueError("Features must be finite; labels must be 0 or 1.")
        data.append(values)
    if len(data) < 2:
        raise ValueError("Provide at least two rows for training and testing.")
    return data

class Perceptron:
    def __init__(self):
        self.w = [random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1)]
        self.threshold = .9
        self.alpha = 0.05
        self.loss_curve = []
        self.acc_curve = []   

    def train(self, data, target_acc, max_epochs):

        data = validate_data(data)
        if not 0 < target_acc <= 1 or max_epochs < 1:
            raise ValueError("Accuracy must be 1–100% and epochs positive.")
        self.loss_curve.clear()
        self.acc_curve.clear()
        random.shuffle(data)
        split = int(len(data) * 0.7)

        train_data = data[:split]
        test_data = data[split:]

        for epoch in range(max_epochs):

            sse = 0
            correct = 0

            for x1, x2, x3, yd in train_data:

                x = x1*self.w[0] + x2*self.w[1] + x3*self.w[2] + self.threshold
                ya = step(x)
                e = yd - ya
                self.w[0] += self.alpha * e * x1
                self.w[1] += self.alpha * e * x2
                self.w[2] += self.alpha * e * x3
                sse += e**2
                if ya == yd:
                    correct += 1

            acc = correct / len(train_data)
            self.loss_curve.append(sse)
            self.acc_curve.append(acc)  

            if acc >= target_acc:
                break

        test_sse = 0

        for x1, x2, x3, yd in test_data:

            x = x1*self.w[0] + x2*self.w[1] + x3*self.w[2] + self.threshold
            ya = step(x)

            e = yd - ya
            test_sse += e**2

        return {
            "train_loss": self.loss_curve[-1],
            "test_loss": test_sse,
            "epochs": len(self.loss_curve)
        }

    def predict(self, x1, x2, x3):
        x = x1*self.w[0] + x2*self.w[1] + x3*self.w[2] + self.threshold
        return step(x)
