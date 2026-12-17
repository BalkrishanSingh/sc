# Practical 6: Hebb's rule for the AND gate (bipolar inputs and targets)

# Each row is (x1, x2, target)
data = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, -1)]

w1, w2, b = 0, 0, 0   # initial weights and bias


def show_row(values):
    print("".join(f"{v:>5}" for v in values))


print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print("Training (one pass over the data):")
show_row(["x1", "x2", "t", "dw1", "dw2", "db", "w1", "w2", "b"])
for x1, x2, t in data:
    # Hebb rule: change in weight = input * target
    dw1, dw2, db = x1 * t, x2 * t, t
    w1, w2, b = w1 + dw1, w2 + dw2, b + db
    show_row([x1, x2, t, dw1, dw2, db, w1, w2, b])

print(f"\nFinal weights: w1 = {w1}, w2 = {w2}, b = {b}\n")

print("Testing:")
show_row(["x1", "x2", "net", "y", "t"])
for x1, x2, t in data:
    net = x1 * w1 + x2 * w2 + b
    y = 1 if net >= 0 else -1
    show_row([x1, x2, net, y, t])
