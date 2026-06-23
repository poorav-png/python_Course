import seaborn as sns

import matplotlib.pyplot as plt


# Load dataset

tips = sns.load_dataset("tips")


sns.barplot(x='day', y='total_bill', data=tips)


plt.show()