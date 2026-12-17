# Practical 9: Error Back Propagation Algorithm (EBPA) Learning with Momentum

import math
import random

random.seed(77)

# 3-input Odd Parity problem
X = [
    [0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 1],
    [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]
]
Y = [[0], [1], [1], [0], [1], [0], [0], [1]]

def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-max(min(x, 15), -15)))

def dsigmoid(y):
    return y * (1.0 - y)

n_in, n_hid, n_out = 3, 4, 1
wh = [[random.uniform(-0.5, 0.5) for _ in range(n_hid)] for _ in range(n_in)]
bh = [random.uniform(-0.5, 0.5) for _ in range(n_hid)]
wo = [random.uniform(-0.5, 0.5) for _ in range(n_hid)]
bo = random.uniform(-0.5, 0.5)

dwh_prev = [[0.0]*n_hid for _ in range(n_in)]
dbh_prev = [0.0]*n_hid
dwo_prev = [0.0]*n_hid
dbo_prev = 0.0

lr = 0.55
alpha = 0.35  # Momentum coefficient

print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print(f"Training EBPA with Momentum (learning rate = {lr}, alpha = {alpha})...")
print("Epoch      MSE Error")
for epoch in range(1, 12001):
    total_err = 0
    for x, t in zip(X, Y):
        h = [sigmoid(sum(x[i]*wh[i][j] for i in range(n_in)) + bh[j]) for j in range(n_hid)]
        o = sigmoid(sum(h[j]*wo[j] for j in range(n_hid)) + bo)
        err = t[0] - o
        total_err += err**2
        
        delta_o = err * dsigmoid(o)
        delta_h = [delta_o * wo[j] * dsigmoid(h[j]) for j in range(n_hid)]
        
        # Momentum-augmented weight updates
        for j in range(n_hid):
            dwo = lr * delta_o * h[j] + alpha * dwo_prev[j]
            wo[j] += dwo
            dwo_prev[j] = dwo
            
            for i in range(n_in):
                dwh = lr * delta_h[j] * x[i] + alpha * dwh_prev[i][j]
                wh[i][j] += dwh
                dwh_prev[i][j] = dwh
                
            dbh = lr * delta_h[j] + alpha * dbh_prev[j]
            bh[j] += dbh
            dbh_prev[j] = dbh
            
        dbo = lr * delta_o + alpha * dbo_prev
        bo += dbo
        dbo_prev = dbo
        
    if epoch in [1, 3000, 6000, 9000, 12000]:
        print(f"{epoch:5d}      {total_err / len(X):.5f}")

print("\nTesting 3-bit Odd Parity:")
print("  Inputs       Target  Predicted  Class")
for x, t in zip(X, Y):
    h = [sigmoid(sum(x[i]*wh[i][j] for i in range(n_in)) + bh[j]) for j in range(n_hid)]
    o = sigmoid(sum(h[j]*wo[j] for j in range(n_hid)) + bo)
    print(f"  {x}      {t[0]}       {o:.4f}     {round(o)}")
