# Exercise 3: Differentiation and Gradient Descent (Q12-Q16)

# Q12-Q14. Derivatives (analytical - no code in the notebook)
# Q12. f(x) = 3x² + 5x + 2            ->  f′(x) = 6x + 5
# Q13. f(x) = x³ + 4x² + 6x + 5       ->  f′(x) = 3x² + 8x + 6
# Q14. f(x) = 2x² + 3x, at x = 2      ->  f′(x) = 4x + 3, f′(2) = 11

# Q15. Gradient descent on f(x) = x² (x₀ = 4, learning rate 0.1, 5 iterations)
import matplotlib.pyplot as plt
import numpy as np

x, pts = 4.0, [4.0]

for i in range(5):
    x = x - 0.1 * (2 * x)
    pts.append(x)
    print("Iteration", i + 1, ": x =", round(x, 5))

# Q16. Plot f(x) = x² and display the gradient descent updates
t = np.linspace(-4.5, 4.5, 100)

plt.plot(t, t**2)
plt.plot(pts, [p**2 for p in pts], 'ro--')
plt.title("Gradient Descent on f(x)=x^2")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
