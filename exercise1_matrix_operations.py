# Exercise 1: Matrix Operations (Q1-Q6)

# Setup
import numpy as np

A = np.array([[2, 4], [3, 5], [4, 6]])
B = np.array([[1, 3], [2, 4], [5, 3]])

# Q1. Calculate A + B
print("A+B =\n", A + B)

# Q2. Calculate A − B
print("A-B =\n", A - B)

# Q3. Calculate A × B (element-wise product)
print("Element-wise A*B =\n", A * B)

# Q4. Find the transpose of A
print("A^T =\n", A.T)

# Q3 · Q5 · Q6. Matrix product A @ B, determinant and inverse of A
operations = [
    ("A@B", lambda: A @ B),
    ("det", lambda: np.linalg.det(A)),
    ("inv", lambda: np.linalg.inv(A)),
]

for name, f in operations:
    try:
        f()
    except Exception:
        print(name, ": not possible")
