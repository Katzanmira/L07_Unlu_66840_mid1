import numpy as np

np.random.seed(40)

A_shape = (3, 5)
m, s = 3, 1

A_MSU = np.random.normal(m, s, size=A_shape)

print("A_MSU:")
print(A_MSU)
print("\nEntire array:")
print("Min:", np.min(A_MSU))
print("Mean:", np.mean(A_MSU))
print("Median:", np.median(A_MSU))
print("Max:", np.max(A_MSU))
print("\nRow-wise:")
print("Min:", np.min(A_MSU, axis=1))
print("Mean:", np.mean(A_MSU, axis=1))
print("Median:", np.median(A_MSU, axis=1))
print("Max:", np.max(A_MSU, axis=1))
print("\nColumn-wise:")
print("Min:", np.min(A_MSU, axis=0))
print("Mean:", np.mean(A_MSU, axis=0))
print("Median:", np.median(A_MSU, axis=0))
print("Max:", np.max(A_MSU, axis=0))
