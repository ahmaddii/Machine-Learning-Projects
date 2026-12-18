from numpy import random
import seaborn as sns
import matplotlib.pyplot as plt

data = {
  "normal": random.normal(scale=2, size=1000),
  "logistic": random.logistic(size=1000)
}

sns.displot(data,kind="kde")

plt.show()

#x = random.logistic(loc=1,scale=2,size=(2,3))

#print(x)