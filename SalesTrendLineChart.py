
import matplotlib.pyplot as plt

months= ["january","february","march","april","may"]
sales= [200,250,180,300,280]

plt.plot(months,sales,color="red",marker="o",linestyle=":",)
plt.grid(True)
plt.legend()
plt.title("Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()