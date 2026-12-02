import numpy as np
original_array = np.array([1, 2, 3])
x = original_array.copy() # it now own there data it dosent original so that one remain same
x[0] = 5
print(original_array)