marks = int(input("Enter your marks: "))
income = int(input("Enter family income: "))

if marks >= 90 and income <= 200000:
    print("100% Scholarship")
elif marks >= 80 and income <= 300000:
    print("50% Scholarship")
else:
    print("No Scholarship")