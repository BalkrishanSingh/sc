# Practical 7: Delta rule (Widrow-Hoff / LMS) for the AND gate
# Bipolar inputs and targets, linear output during training

# Each row is (x1, x2, target)
data = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, -1)]

w1, w2, b = 0.1, 0.1, 0.1   # initial weights and bias
lr = 0.15                    # learning rate
EPOCHS = 10

print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print("Epoch      w1      w2       b   Total Error")
for epoch in range(1, EPOCHS + 1):
    total_error = 0
    for x1, x2, t in data:
        y_in = x1 * w1 + x2 * w2 + b   # linear net input
        error = t - y_in
        # Delta rule: w = w + lr * (t - y_in) * x
        w1 += lr * error * x1
        w2 += lr * error * x2
        b += lr * error
        total_error += error ** 2
    print(f"{epoch:>5}  {w1:>6.3f}  {w2:>6.3f}  {b:>6.3f}  {total_error:>12.4f}")

print("\nTesting (y = 1 if y_in >= 0 else -1):")
print("   x1   x2    y_in    y    t")
for x1, x2, t in data:
    y_in = x1 * w1 + x2 * w2 + b
    y = 1 if y_in >= 0 else -1
    print(f"{x1:>5}{x2:>5}{y_in:>8.3f}{y:>5}{t:>5}")
