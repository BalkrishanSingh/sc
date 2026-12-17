# Practical 8: Back Propagation Algorithm for XOR logic function

import math
import random

random.seed(77)

# 2 inputs, 2 hidden neurons, 1 output neuron
X = [[0, 0], [0, 1], [1, 0], [1, 1]]
Y = [[0], [1], [1], [0]]

# Sigmoid activation and derivative
def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-max(min(x, 15), -15)))

def dsigmoid(y):
    return y * (1.0 - y)

# Initialize network weights and biases
wh = [[random.uniform(-0.5, 0.5) for _ in range(2)] for _ in range(2)]
bh = [random.uniform(-0.5, 0.5) for _ in range(2)]
wo = [random.uniform(-0.5, 0.5) for _ in range(2)]
bo = random.uniform(-0.5, 0.5)
lr = 0.6

print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print("Training Multi-Layer Perceptron using Back Propagation...")
print("Epoch     MSE Loss")
for epoch in range(1, 10001):
    epoch_err = 0
    for x, target in zip(X, Y):
        # Forward pass
        h = [sigmoid(x[0]*wh[0][j] + x[1]*wh[1][j] + bh[j]) for j in range(2)]
        o = sigmoid(sum(h[j]*wo[j] for j in range(2)) + bo)
        err = target[0] - o
        epoch_err += err * err
        
        # Backward error propagation
        delta_o = err * dsigmoid(o)
        delta_h = [delta_o * wo[j] * dsigmoid(h[j]) for j in range(2)]
        
        # Update weights and biases
        for j in range(2):
            wo[j] += lr * delta_o * h[j]
            wh[0][j] += lr * delta_h[j] * x[0]
            wh[1][j] += lr * delta_h[j] * x[1]
            bh[j] += lr * delta_h[j]
        bo += lr * delta_o
        
    if epoch in [1, 2500, 5000, 7500, 10000]:
        print(f"{epoch:5d}     {epoch_err / 4:.5f}")

print("\nTesting XOR Network:")
print("  Input     Target  Predicted  Class")
for x, target in zip(X, Y):
    h = [sigmoid(x[0]*wh[0][j] + x[1]*wh[1][j] + bh[j]) for j in range(2)]
    o = sigmoid(sum(h[j]*wo[j] for j in range(2)) + bo)
    print(f"  {x}     {target[0]}       {o:.4f}     {round(o)}")
