num1 = int(input("Enter your first number : "))
num2 = int(input("Enter your second number : "))

calculation = input("Choose your operator [ + , - , * , / ] - ")

if calculation == "+" :
    print("The sum of these numbers are ",num1+num2)
elif calculation == "-" :
    print("The minus of these numbers are ",num1-num2)
elif calculation == "*" :
    print("The multipication of these numbers are ",num1*num2)
elif calculation == "/" :
    print("The divisible of these numbers are ",num1/num2)
else :
    print("Division by zero is not allowed")