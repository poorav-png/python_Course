num=int(input("Enter your first number : "))
num2=int(input("Enter your second number : "))
greater= lambda num,num2: num if num>=num2  else num2
print(greater(num,num2))