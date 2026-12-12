import numpy as np

arr1 = np.array([1,2,3,3,3,4,5])

print(np.where(arr1%2 == 1)) # find where odd
print(np.where(arr1 == 3))

print(np.where(arr1%2 == 0)) # where even


arr2 = np.array([6, 7, 8, 9])

x = np.searchsorted(arr2,7,side="right") # find index where 7 can be inserted

y = np.searchsorted(arr2,7)

arr3 = np.array([1, 3, 5, 7])

z = np.searchsorted(arr3,[2,4,6])

print(z)


print(x)
print(y)


