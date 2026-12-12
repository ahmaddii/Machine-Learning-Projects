import numpy as np

arr = np.array([41,42,43,44])

arr2 = np.array([1, 2, 3, 4, 5, 6, 7])

new_filter = arr > 43

print(arr[new_filter])


filter_array = []

filter_even_array = []

for i in arr:
            if i > 42:
                    filter_array.append(True)
            else:
                    filter_array.append(False)

new_array = arr[filter_array]

print(new_array)
print(filter_array)



for i in arr2:

        if i % 2 == 0:
                filter_even_array.append(True)
        else:
                filter_even_array.append(False)

new_array2 = arr2[filter_even_array]


print(new_array2)
print(filter_even_array)
                


#x = [True,False,True,False]

#new_array = arr[x] # hardcoded filter

#print(new_array)

