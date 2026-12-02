import numpy as np

arr = np.array([
            [1,2,3,4],
            [6,7,8,9]
]) # 2D array

print(arr.shape) # 2,4 means 2 rows 0,1 and 4 column of each it tell us size of the array

print(arr.ndim) # tells actual dimenstions

print(arr.size)

new_array = np.array([1,2,3,4],ndmin=5)

print(new_array)
print(new_array.ndim)
print(new_array.size)
