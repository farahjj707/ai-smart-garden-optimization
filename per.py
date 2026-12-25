import tkinter as tk
from tkinter import filedialog
from openpyxl import load_workbook
import random
from SAgui import open_garden 


def step(x):
    return 1 if x >= 0 else 0


def load_excel(file_path):
    wb = load_workbook(file_path)
    sheet = wb.active

    data = []

    for row in sheet.iter_rows(values_only=True):
        if row[0] is None:
            continue
        data.append(list(row))

    try:
        float(data[0][0])
    except:
        data = data[1:]

    return data


class Perceptron:
    def __init__(self):
        self.w = [random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1)]
        self.threshold = .9
        self.alpha = 0.05
        self.loss_curve = []
        self.acc_curve = []   

    def train(self, data, target_acc, max_epochs):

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


model = None


def upload_file():
    path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
    file_label.config(text=path)


def learn():
    global model

    file_path = file_label.cget("text")

    data = load_excel(file_path)

    acc = float(acc_entry.get()) / 100
    epochs = int(epoch_entry.get())

    model = Perceptron()
    result = model.train(data, acc, epochs)

    train_loss.set(result["train_loss"])
    test_loss.set(result["test_loss"])
    epochs_used.set(result["epochs"])

    weights_var.set(
        f"W1={model.w[0]:.3f}, W2={model.w[1]:.3f}, W3={model.w[2]:.3f}"
    )

    status.set("Training done Accept model?")

    draw_curve()


def accept():
    status.set("Model accepted You can predict now")
    predict_btn.config(state="normal")
    next_btn.config(state="normal")


def predict():
    x1 = int(e1.get())
    x2 = int(e2.get())
    x3 = int(e3.get())

    res = model.predict(x1, x2, x3)

    output.set(" Need Water" if res == 1 else " No Water")


def next_step():
     if model is None:
        status.set("Train the model first!")
        return
     open_garden(model)


def draw_curve():
    if model is None:
        return

    canvas.delete("all")

    if graph_mode.get() == "loss":
        curve = model.loss_curve
    else:
        curve = model.acc_curve

    if len(curve) < 2:
        return

    max_v = max(curve)

    w = 500
    h = 200

    step_x = w / (len(curve) - 1)

    points = []

    for i, v in enumerate(curve):
        x = i * step_x
        y = h - (v / max_v) * h
        points.append((x, y))

    for i in range(len(points) - 1):
        canvas.create_line(
            points[i][0], points[i][1],
            points[i+1][0], points[i+1][1],
            fill="blue", width=2
        )


def on_mouse_move(event):
    if model is None:
        return

    if graph_mode.get() == "loss":
        curve = model.loss_curve
        label = "Loss"
    else:
        curve = model.acc_curve
        label = "Acc"

    if len(curve) < 2:
        return

    w = 500
    step_x = w / (len(curve) - 1)

    epoch = int(event.x / step_x)
    epoch = max(0, min(epoch, len(curve)-1))

    value = curve[epoch]

    info_label.config(
        text=f"Epoch: {epoch} | {label}: {value:.4f} | X:{event.x} Y:{event.y}"
    )


root = tk.Tk()
root.title("Plant AI System")
root.geometry("1000x650")

left = tk.Frame(root, bg="white", width=450)
left.pack(side="left", fill="y")

right = tk.Frame(root, bg="#f2f2f2")
right.pack(side="right", fill="both", expand=True)


tk.Label(left, text=" Plant AI", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

tk.Button(left, text="Upload Excel", command=upload_file, bg="green", fg="white").pack()
file_label = tk.Label(left, text="No file", bg="white")
file_label.pack()

tk.Label(left, text="Accuracy %", bg="white").pack()
acc_entry = tk.Entry(left)
acc_entry.pack()

tk.Label(left, text="Max Epochs", bg="white").pack()
epoch_entry = tk.Entry(left)
epoch_entry.pack()

tk.Button(left, text="TRAIN", command=learn, bg="green", fg="white").pack(pady=10)

train_loss = tk.StringVar()
test_loss = tk.StringVar()
epochs_used = tk.StringVar()
status = tk.StringVar()
weights_var = tk.StringVar()  

tk.Label(left, text="Train Loss", bg="white").pack()
tk.Label(left, textvariable=train_loss, bg="white").pack()

tk.Label(left, text="Test Loss", bg="white").pack()
tk.Label(left, textvariable=test_loss, bg="white").pack()

tk.Label(left, text="Epochs", bg="white").pack()
tk.Label(left, textvariable=epochs_used, bg="white").pack()
tk.Label(left, text="Weights", bg="white").pack()
tk.Label(left, textvariable=weights_var, bg="white").pack()

tk.Label(left, textvariable=status, bg="white", fg="blue").pack(pady=10)

tk.Button(left, text="ACCEPT", command=accept, bg="green", fg="white").pack()
tk.Button(left, text="RETRAIN", command=learn, bg="green", fg="white").pack()

tk.Label(right, text="PREDICTION", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(right, text="Soil").pack()
e1 = tk.Entry(right)
e1.pack()

tk.Label(right, text="Last Watered").pack()
e2 = tk.Entry(right)
e2.pack()

tk.Label(right, text="Plant Type").pack()
e3 = tk.Entry(right)
e3.pack()

predict_btn = tk.Button(right, text="PREDICT", command=predict, state="normal")
predict_btn.pack(pady=10)

output = tk.StringVar()
tk.Label(right, textvariable=output, font=("Arial", 14)).pack()

next_btn = tk.Button(right, text="NEXT", command=next_step)
next_btn.pack(pady=10)

graph_mode = tk.StringVar(value="loss")
tk.Radiobutton(right, text="Loss", variable=graph_mode, value="loss", command=draw_curve).pack()
tk.Radiobutton(right, text="Accuracy", variable=graph_mode, value="acc", command=draw_curve).pack()

info_label = tk.Label(right, text="", bg="#f2f2f2")
info_label.pack()

canvas = tk.Canvas(right, bg="white", height=200)
canvas.pack(fill="both", expand=True)

canvas.bind("<Motion>", on_mouse_move)

root.mainloop()

