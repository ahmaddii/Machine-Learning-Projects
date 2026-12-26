import numpy as np

arr = np.array([1, 2, 3, 4])

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

arr = np.array([5, 6, 7, 8])

newarr = np.cumprod(arr)

y = np.prod([arr1, arr2],axis=1)


x = np.prod(arr)

print(newarr)
print(x)
print(y)