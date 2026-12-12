import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])


new_array = np.concatenate((arr1,arr2))

print(new_array)


# so for 2D

arr_3 = np.array([[1,2,3],[4,5,6]])

arr_4 = np.array([[5,6,7],[8,9,10]])

arra_2d = np.concatenate((arr_3,arr_4),axis=1)

print(arra_2d) # 1=axis horizentally join hoga and axis=0 vertically join hoga

# . stack we can use it

# .hstack also use to combine the rows horizental stack bnye ga

# .vstack vertically stack bnye ga 

# dstack as well we can do for depth vertical height