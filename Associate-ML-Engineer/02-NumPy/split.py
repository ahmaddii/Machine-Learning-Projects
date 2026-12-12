import numpy as np

arr = np.array([1,2,3,4,5,6])

new_array = np.array_split(arr,4)

print(new_array[0])

print(new_array[1])

arr2D = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])

d_array = np.array_split(arr2D,3)

# use hsplit with axis=1 for vertical column split

print(d_array)





# we also have split methid but it dosent auto adjust the elements if we have less elements in the array

