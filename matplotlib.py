import seaborn as sns
import matplotlib.pyplot as plt

sns.set_style("darkgrid")
sns.set_palette("dark")
sns.lineplot(x=[1,2,3,4], y=[2,5,7,9])
plt.title("Styled with Seaborn")
plt.show()