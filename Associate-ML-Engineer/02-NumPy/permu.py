import numpy as np
from numpy import random

x = np.array([1,2,3,4,5])

y = np.array([1,2,3,4,5])

print(random.permutation(y))
print(y)

random.shuffle(x)

print(x)