num1 = int(input('Enter your first number : '))
num2 = int(input('Enter your second number : '))
num3 = int(input('Enter your third mumber : '))

if num1>= num2 and num1>= num3 :
    print(num1," A Is the largest number ")
elif num2 >= num1 and num2>= num3 :
    print(num2," B Is the largest number ")
else :
    print(num3," C Is the largest number ")