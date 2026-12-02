import numpy as np

# 1D to 2D

arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

new_array = arr.reshape(4,3)

print(new_array.shape)

three_d_array = arr.reshape(2,3,2)

print(three_d_array)

check_array = np.array([1, 2, 3, 4, 5, 6, 7, 8])

print(check_array.reshape(2, 4).base) # returns original means it is a view it changes the orginal array if none it returns None dosent change the original

# we can pass -1 for any one dimentsion numpy determine on there own

u_arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

unknown = u_arr.reshape(2, 2, -1) # 2*2 

print(unknown)


# [[1,2,3,4],[5,6,7,8]]


# Flattening the arrays means converting multidimentioanal array into 1D
# with -1 we can acheive this
#Note: There are a lot of functions for changing the shapes of arrays in numpy flatten, ravel and also for rearranging the elements rot90, flip, fliplr, flipud etc. These fall under Intermediate to Advanced section of numpy.

flatt = np.array([[1,2,3],[4,5,6]])

flatt_array = flatt.reshape(-1)

print(flatt)
print(flatt_array)