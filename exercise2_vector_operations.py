# Exercise 2: Vector Operations (Q7-Q11)

# Setup
import numpy as np

X = np.array([2, 4, 6])
Y = np.array([1, 3, 5])

# Q7. Addition of X and Y
print("X+Y =", X + Y)

# Q8. Dot product of X and Y
print("Dot =", np.dot(X, Y))

# Q9. Magnitude (Euclidean norm) of X
print("|X| =", round(np.linalg.norm(X), 3))

# Q10. Euclidean distance between X and Y
print("Distance =", round(np.linalg.norm(X - Y), 3))

# Q11. Implement all the above operations using NumPy
# Implemented with NumPy in the code for Q7-Q10 above.
