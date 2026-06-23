#temperature data of 7 days 
#data is 32,35,30,31,29,36,34
#use numpy , find avg temp , maximum temp, minimum temp , total temp

import numpy as np

temp1=int(input("Enter the temperature of the sunday in : "))
temp2=int(input("Enter the temperature of the monday : "))
temp3=int(input("Enter the temperature of the tuesday : "))
temp4=int(input("Enter the temperature of the wednesday : "))
temp5=int(input("Enter the temperature of the thursday : "))
temp6=int(input("Enter the temperature of the friday  : "))
temp7=int(input("Enter the temperature of the saturday  : "))


data=[temp1,temp2,temp3,temp4,temp5,temp6,temp7]
print("Maximum temperature ",np.max(data))
print("Minimum temperature ",np.min(data))
print("Average temperature ",np.mean(data))
print("Total temperature ",np.sum(data))