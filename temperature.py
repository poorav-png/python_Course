import numpy as np
import streamlit as st


st.title("Temperature Data Analysis")

temp1=int(input("Enter the temperature of the sunday in : "))
temp2=int(input("Enter the temperature of the monday : "))
temp3=int(input("Enter the temperature of the tuesday : "))
temp4=int(input("Enter the temperature of the wednesday : "))
temp5=int(input("Enter the temperature of the thursday : "))
temp6=int(input("Enter the temperature of the friday  : "))
temp7=int(input("Enter the temperature of the saturday  : "))


#temperature Array
temperature_data = np.array([temp1,temp2,temp3,temp4,temp5,temp6,temp7])

#calculations
average_temp=np.mean(temperature_data)
max_temp=np.max(temperature_data)
min_temp=np.min(temperature_data)
total_temp=np.sum(temperature_data)

#display Data
st.write("Temperature Data : ", temperature_data)

#display results

st.write("Average Temperature : ",average_temp)
st.write("Maximum Temperature : ",max_temp)
st.write("Minimum Temperature : ",min_temp)
st.write("Total Temperature : ",total_temp)