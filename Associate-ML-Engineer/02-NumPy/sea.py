import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random

#sns.displot([0,1,2,3,4,5,6,7],kind="kde") # dont want histograms

#sns.displot(random.normal(loc=1,scale=2,size=(2,3)),kind="kde")

sns.displot(random.normal(size=1000),kind="kde")

plt.show()

#plt.show()

#print(x)


#plt.show()