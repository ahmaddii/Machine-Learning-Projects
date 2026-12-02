import numpy as np

arr = np.array([1,2,3,4,5])

for i in arr:
            print(i)

two_d_array = np.array([[1,2,3],[4,5,6]])

for i in two_d_array:
        print(two_d_array)

# But I want to iterate over the inside scaler elements to return for that we do 

for i in two_d_array:
        for y in i:
                print(y)

# for 3D array iteration

three_array = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

for i in three_array:
        print(i)

for i in three_array:
        for y in i:
                for z in y:
                        print(z)


# if wanted to return a scaler elements inside the higher it will be diifcult to write that long nested loops to return scaler elements 
# so that problem can be fixed with the helper function nditer()

another_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for i in np.nditer(another_3d): # simple to the point useful for high dimensions
        print(i)


#Parameter	Simple meaning
#op_dtypes=['S']	Convert values to byte-strings while iterating
#flags=['buffered']	Allow temporary storage for conversion

bao_array = np.array([1,2,3,4])

for i in np.nditer(bao_array,flags=["buffered"],op_dtypes="S"):
        print(i)

skip__array = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

for i in np.nditer(skip__array[:,::2]):  # all rows and 2nd element of each scaler
        print(i)

for idx,i in np.ndenumerate(skip__array):
            print(idx,i)


enumerate_array = np.array([1,2,3,4])

for idx,i in np.ndenumerate(enumerate_array):
        print(idx,i)