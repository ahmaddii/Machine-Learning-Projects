import numpy as np

arr = np.array([1,2,3,4,5])

new_array = arr.copy() # now it own there own data it dosent affect original

arr[0] = 42

arr_2 = np.array([1,2,3,4,5])

view_array = arr_2.view() # now it dosent own the data if I change original the view value also changes

view_array[1] = 50

arr_2[0] = 45


print(arr)
print(new_array)


print(arr_2)
print(view_array)

print(view_array.base) # original array return kiya means data nhi own krha
print(new_array.base) # None means data own krha ha