import numpy as np

np.random.seed(40)

m, M = 2, 14
A_shape = (9, 12)
x, y = 2, 3
a_shape = (3, 2)
newValue = 54

A_MSU = np.random.randint(m, M, size=A_shape)

print("A_MSU:")
print(A_MSU)

a_MSU = A_MSU[x:x+a_shape[0], y:y+a_shape[1]].copy()

print("\na_MSU:")
print(a_MSU)

a_MSU[-1, -1] = newValue

print("\nModified a_MSU:")
print(a_MSU)
print("\nA_MSU after modifying a_MSU:")
print(A_MSU)

b_MSU = np.random.randint(1, 4, size=(a_MSU.shape[0], 1))

print("\nb_MSU:")
print(b_MSU)
print("b_MSU shape:", b_MSU.shape)
print("\na_MSU * b_MSU:")
print(a_MSU * b_MSU)
