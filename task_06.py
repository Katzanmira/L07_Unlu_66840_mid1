import numpy as np
from scipy.spatial.distance import cdist

np.random.seed(40)

quantity = 9

A_MSU = np.random.rand(quantity, 3)

print("A_MSU:")
print(A_MSU)
print("A_MSU shape:", A_MSU.shape)

dist_XY = cdist(A_MSU, A_MSU)

np.fill_diagonal(dist_XY, np.inf)

nearest_XY = np.argmin(dist_XY, axis=1)

print("\nDistance to nearest point for each point:")
for i in range(quantity):
    nearest_dist_XY = dist_XY[i, nearest_XY[i]]
    print(f"Point {i}: {nearest_dist_XY:.4f}")
