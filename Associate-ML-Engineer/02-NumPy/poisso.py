import numpy as np
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

data = {
            "normal": random.normal(loc=50,scale=7,size=1000),
            "poisson": random.poisson(lam=50,size=1000)
}

new_data = {
  "binomial": random.binomial(n=1000, p=0.01, size=1000),
  "poisson": random.poisson(lam=10, size=1000)
}

#sns.displot(random.poisson(lam=2,size=(1000)))

# Normal is continues

# poisson is descrete has unlimited possible distributions

# where as bionimal distributin descrete which has only two possible outcomes

sns.displot(data,kind="kde")
sns.displot(new_data,kind="kde")

plt.show()