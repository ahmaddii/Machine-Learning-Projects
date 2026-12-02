import numpy as np

Numpy = np.array([1,2,3,4,5,6]) # 1 D array
          
b = np.array([[1,2,3],[4,5,6]]) # 2D Array

print("Row or column",b[0,1]) # 0 row mein 1 index column ki value

print("Row or column",b[1,2])

print(Numpy.ndim)
print(b.ndim)



print(Numpy)

print(type(Numpy))

print(np.__version__)

arr = np.array(42) # 0D Array

print(arr)

three_d_array = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]]) # 3D Array

print(three_d_array.ndim)

arr = np.array([1, 2, 3, 4])

print(arr[1] + arr[2])


# accesing the 3D arrays

#go to 2nd array means 1 wala us k1 wale array mein se 2nd wali element ki index value ko print krdo

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

print(arr[1, 1, 2])

arr2 = np.array([1, 2, 3, 4, 5, 6, 7])

# 0 , 1 , 2, 3 ,4 ,5 ,6
# 1 , 2,  3 ,4 ,5, 6, 7 

# = 1,3,5,7

#::2

# 2 ,3, 4 ,5 = 4

print(arr2[1:5:2]) # slicing step

print(arr2[::2]) # return every other element # means start nhi diya to 0 index se start karo 
# and end nhi diya to end tak jao or 2 ka step le ke 

# 2D array ki slicing

arr2D = np.array([[1,2,3,4],[5,6,7,8]])

# 0,1,2,3
# 5,6,7,8
# 0,1,2,3
# 1,2,3,4

# 0 ,1 ,2 ,3
# 1 ,2 ,3 ,4

print(arr2D[1,1:4])
print(arr2D[0,2:4])

print(arr2D[0:2, 1:4])

# means 

# 0 row  = 0,1,2,3, columns with value = 1,2,3,4 = 1,2,3 = 2,3,4
# 1 Row  = 0,1,2,3, columns with value = ,5,6,7,8 means 1:4 = 1,2,3 = 6,7,8

c = np.array([1, 2, 3, 4, 5, 6, 7])

print(c[:2])

print(c.dtype)

text = np.array(['apple', 'banana', 'cherry'])

print(text.dtype)

expected_data_type = np.array([1,2,3,4],dtype="S")

print(expected_data_type)

print(expected_data_type.dtype)

point_array = np.array([1.1, 2.1, 3.1])

new_array = point_array.astype("i") # we can pass simply int as well

print(new_array)

print(point_array.dtype)

print(new_array.dtype)

boly = np.array([-1, 0, 1])
newarr = boly.astype(bool)

print(newarr)

print(newarr.dtype)

