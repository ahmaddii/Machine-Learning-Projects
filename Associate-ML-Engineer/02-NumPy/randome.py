from numpy import random

x = random.randint(100,size=100)

y = random.rand()

# generate 1 D array with items contains from 1 to 100 with size 5 means only 5 hi chaye


z = random.randint(100,size=5)

# generate 2D array
array_2d = random.randint(100,size=(3,5))

print(array_2d)

print(x)

print(y)

print(z)

# choice is used for exist array to get random

new_array = random.choice([3,5,7,8,9],size=(3,5))

print(new_array)


# random distribution


disti_array = random.choice([3,5,7,9],p=[0.1,0.3,0.6,0.0],size=100)

disti_array_2D = random.choice([3,5,7,9],p=[0.1,0.3,0.6,0.0],size=(3,5))


print(disti_array_2D)
print(disti_array)