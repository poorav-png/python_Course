import matplotlib.pyplot as plt

quantity = [1,6,12,18,24,30]
apple= [10,22,15,28,12,24]

plt.plot(quantity,apple, color = "green", marker ="o" , linestyle=":" , label="Line 1 ")
plt.title("Customized Line Plot")
plt.xlabel("salary")
plt.ylabel("month")
plt.grid(True)
plt.legend()
plt.show()