# Exercise 5: Probability Calculations (Q23-Q28)

# Setup
import numpy as np

r, b, g = 5, 3, 2
n = r + b + g

# Q23. Probability of selecting a red ball
print("P(Red) =", r / n)

# Q24. Probability of selecting a blue ball
print("P(Blue) =", b / n)

# Q25. Probability of selecting a green ball
print("P(Green) =", g / n)

# Q26. Probability of selecting either a red or blue ball
print("P(Red or Blue) =", (r + b) / n)

# Q27. Probability of not selecting a green ball
print("P(Not Green) =", 1 - g / n)

# Q28. Verify the calculations using a Python program
# Q23-Q27 above are computed by the program.
