import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

# arithemetic work

arr3 = np.array([-1, -2, 1, 2, 3, -4])

newarr = np.absolute(arr3)

print(np.add(arr1,arr2))
print(np.subtract(arr1,arr2))
print(np.divide(arr1,arr2))
print(np.remainder(arr1,arr2))
print(np.power(arr1,arr2))
print(np.divmod(arr1,arr2))

print(newarr)

