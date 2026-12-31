num1 = float(input("Enter 1st number : "))
num2 = float(input("Enter 2nd number : "))

op = input("Enter the operator : ")

if op == "+":
    result=num1+num2
elif op == "-":
    result=num1-num2
elif op == "*":
    result=num1*num2
elif op == "/":
    result=num1/num2
else:
    print(f"Invalid Operator.")
    exit(0)

print(f"{round(result , 3)}")