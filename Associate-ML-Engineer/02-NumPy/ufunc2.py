import numpy as np

def add(x,y):
            return x + y

myadd = np.frompyfunc(add,2,1)

print(myadd([1,2,3,4],[5,6,7,8]))


if type(np.add) == np.ufunc:
        print("It is ufunction")
else:
        print("It is not a ufunction")

print(np.concatenate)