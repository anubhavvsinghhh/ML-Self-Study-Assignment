# Exercise 8: Pandas (Q40-Q49)

# Setup
import numpy as np
import pandas as pd

# Q40. Create a Pandas DataFrame using the given data
df = pd.DataFrame({
    "Name": ["Arun", "Banu", "Charan", "Divya", "Esha", "Farhan"],
    "Python": [80, 65, 90, 55, 75, 88],
    "Java": [75, 70, 85, 60, 80, 90],
    "ML": [85, 60, 95, 65, 70, 92],
    "Attendance": [90, 80, 95, 70, 85, 92],
})

# Q41. Display the first three records
print(df.head(3))

# Q42. Number of rows and columns
print("Rows, Columns:", df.shape)

# Q43. Average marks in each subject
print(df[["Python", "Java", "ML"]].mean().round(2))

# Q44. Student with the highest ML marks
print("Top ML:", df.loc[df.ML.idxmax(), "Name"])

# Q45. Students who scored more than 75 in Python
print(df[df.Python > 75])

# Q46. Add a column Total (Python + Java + ML)
df["Total"] = df[["Python", "Java", "ML"]].sum(axis=1)

# Q47. Add a column Average (average of Python, Java, ML)
df["Average"] = (df.Total / 3).round(2)

# Q48. Sort students by average marks in descending order
df = df.sort_values("Average", ascending=False)
print(df.to_string(index=False))

# Q49. Export the DataFrame into a CSV file
df.to_csv("students.csv", index=False)
