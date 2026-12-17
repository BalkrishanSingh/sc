# Practical 10: Forward-Only Counter Propagation Network (CPN)

import math

# Normalized 2D input patterns
X = [
    [0.0, 1.0],
    [1.0, 0.0],
    [0.7071, 0.7071],
    [-0.7071, 0.7071]
]
Y = [1.0, 0.0, 0.5, 0.75]

# Initial Kohonen cluster vectors
w = [
    [0.1, 0.9],
    [0.9, 0.1],
    [0.5, 0.5],
    [-0.5, 0.5]
]
for j in range(4):
    norm = math.sqrt(sum(val**2 for val in w[j]))
    w[j] = [val / norm for val in w[j]]

v = [0.0] * 4  # Grossberg outstar connection weights

alpha = 0.35  # Kohonen learning rate
beta = 0.25   # Grossberg learning rate

print("Name: Balkrishan Singh")
print("URN: 2302492\n")

print("Training Forward-Only Counter Propagation Network (CPN)...")
for epoch in range(1, 101):
    for x, target in zip(X, Y):
        # Kohonen competitive clustering (Winner-take-all)
        dot_products = [sum(x[i]*w[j][i] for i in range(2)) for j in range(4)]
        winner = dot_products.index(max(dot_products))
        
        # Update Kohonen winner weights
        for i in range(2):
            w[winner][i] += alpha * (x[i] - w[winner][i])
        wnorm = math.sqrt(sum(val**2 for val in w[winner]))
        w[winner] = [val / wnorm for val in w[winner]]
        
        # Supervised Grossberg outstar update
        v[winner] += beta * (target - v[winner])
        
    alpha *= 0.98
    beta *= 0.98

print("Training successfully converged in 100 epochs.\n")
print("Testing CPN Associative Mapping:")
print("  Input Vector (x1, x2)    Winner Unit    Target    Predicted Out")
for x, target in zip(X, Y):
    dot_products = [sum(x[i]*w[j][i] for i in range(2)) for j in range(4)]
    winner = dot_products.index(max(dot_products))
    pred = v[winner]
    print(f"  ({x[0]:>7.4f}, {x[1]:>7.4f})         Unit {winner}          {target:.2f}         {pred:.4f}")
