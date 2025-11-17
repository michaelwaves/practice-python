import numpy as np
from sklearn.linear_model import OrthogonalMatchingPursuit

d_model = 4
x = np.array([0.5, -1.2, 0.9, 0.3])

print("Dense hidden state (d_model=4):")
print(x)

np.random.seed(0)
d_sae = 4*d_model
dictionary = np.random.randn(d_model, d_sae)
dictionary /= np.linalg.norm(dictionary, axis=0)

k=3
omp  = OrthogonalMatchingPursuit(n_nonzero_coefs=k)

