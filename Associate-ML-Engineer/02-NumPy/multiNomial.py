from numpy import random

import matplotlib.pyplot as plt
import seaborn as sns

x = random.zipf(a=2,size=1000)

sns.displot(x[x<10])

plt.show()

#x = random.multinomial(n=6, pvals=[1/6, 1/6, 1/6, 1/6, 1/6, 1/6])

#print(x)