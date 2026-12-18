from numpy import random
import seaborn as sns
import matplotlib.pyplot as plt

#x = random.uniform(size=(2,3))

sns.displot(random.uniform(size=1000),kind="kde")

plt.show()

#print(x)