from numpy import random
import seaborn as sns
import matplotlib.pyplot as plt


new_data = {
            "normal": random.normal(loc=50,scale=5,size=1000),
            "bionomial": random.binomial(n=100,p=0.5,size=1000)
}

sns.displot(new_data, kind="kde")

plt.show()



#sns.displot(random.binomial(n=10,p=0.5,size=1000))

#plt.show()


