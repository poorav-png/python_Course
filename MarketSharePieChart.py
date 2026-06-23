
import matplotlib.pyplot as plt

companies=["Apple","Samsung","Xiaomi","Others"]
share=[30,25,20,25]


plt.pie(share,labels=companies,)
plt.grid(True)
plt.title("=====  Market Share  =====")
plt.show()