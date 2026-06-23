# Create a lambda that checks whether a person is eligible to vote.
vote=int(input("Enter your age : "))
a=lambda x: "Eligible to vote " if x>=18 else "Not eligible to vote"
print(a(vote))