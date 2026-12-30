import sys
print(f"system version: {sys.version}")

import numpy as np
print(f"numpy version: {np.version}")
a = np.array([1,2,3])
print(f"Vector: {a}, dot product with itself: {np.dot(a,a)}")