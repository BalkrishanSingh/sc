# Practical 5: Perceptron training algorithm for the AND gate

# Each row is (x1, x2, target)
data = [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)]

w1, w2, b = 0, 0, 0   # initial weights and bias
lr = 1                # learning rate


def predict(x1, x2):
    net = x1 * w1 + x2 * w2 + b
    return 1 if net > 0 else 0   # step activation


def show_row(values):
    print("".join(f"{v:>5}" for v in values))


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

epoch = 0
errors = 1
while errors > 0:
    epoch += 1
    errors = 0
    print(f"Epoch {epoch}")
    show_row(["x1", "x2", "t", "y", "w1", "w2", "b"])
    for x1, x2, t in data:
        y = predict(x1, x2)
        if y != t:
            # Perceptron weight update: w = w + lr * (t - y) * x
            w1 += lr * (t - y) * x1
            w2 += lr * (t - y) * x2
            b += lr * (t - y)
            errors += 1
        show_row([x1, x2, t, y, round(w1, 2), round(w2, 2), round(b, 2)])
    print(f"Errors in this epoch = {errors}\n")

print(f"Training complete. Final weights: w1 = {round(w1, 2)}, w2 = {round(w2, 2)}, b = {round(b, 2)}\n")

print("Testing:")
show_row(["x1", "x2", "y", "t"])
for x1, x2, t in data:
    show_row([x1, x2, predict(x1, x2), t])
