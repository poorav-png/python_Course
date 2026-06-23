import streamlit as st

# title
st.title("Simple Calculator")

# number inputs
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

# operation choice
choice = st.selectbox(
    "Choose Operation",
    ["Addition", "Subtraction", "Multiplication", "Division"]
)

# calculate button
if st.button("Calculate"):

    # addition
    if choice == "Addition":
        answer = num1 + num2

    # subtraction
    elif choice == "Subtraction":
        answer = num1 - num2

    # multiplication
    elif choice == "Multiplication":
        answer = num1 * num2

    # division
    elif choice == "Division":
        if num2 != 0:
            answer = num1 / num2
        else:
            answer = "Cannot divide by zero"

    # show result
    st.write("Result:", answer)