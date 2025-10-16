import numpy as np

np.random.seed(40)

m, M = 2, 13
x, y = 8, 10
XX = 3
id_first = 6684
id_last = 6840

A_MSU = np.random.randint(m, M, (id_first, id_last))
print(f"Shape of A: {A_MSU.shape}")
print(f"A slice with every {XX} row up to row {x}, every {XX} column up to column {y}:")
print(A_MSU[:x:XX, :y:XX])

B_MSU = np.random.randint(m*2, M*2, (id_first, id_last))
print(f"\nShape of B: {B_MSU.shape}")
print(f"B slice with every {XX} row up to row {x}, every {XX} column up to column {y}:")
print(B_MSU[:x:XX, :y:XX])

C_MSU = np.random.randint(m*3, M*3, (id_first, id_last))
print(f"\nShape of C: {C_MSU.shape}")
print(f"C slice with every {XX} row up to row {x}, every {XX} column up to column {y}:")
print(C_MSU[:x:XX, :y:XX])
