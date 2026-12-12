# Exercise 7: NumPy (Q33-Q39)

# Setup
import numpy as np

np.random.seed(42)

# Q33. Create an array of 20 random integers between 1 and 100
a = np.random.randint(1, 101, 20)
print("Array:", a)

# Q34. Find the maximum and minimum values
print("Max:", a.max(), "Min:", a.min())

# Q35. Calculate the mean and median
print("Mean:", a.mean(), "Median:", np.median(a))

# Q36. Sort the array in ascending order
print("Sorted:", np.sort(a))

# Q37. Extract all even numbers
print("Even:", a[a % 2 == 0])

# Q38. Reshape the array into a 4 × 5 matrix
M = a.reshape(4, 5)
print(M)

# Q39. Sum of each row and each column
print("Row sum:", M.sum(axis=1))
print("Column sum:", M.sum(axis=0))
