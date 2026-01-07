import operations as op


a= float(input("Enter number: "))
b= float(input("Enter number: "))

operator = input("Enter Operator: ")

if operator == "+":
    print("Result", round(op.add(a, b)))

elif operator == "-":
    print("Result", round(op.subtract(a, b)))

elif operator == "*":
    print("Result", round(op.multiply(a, b)))

elif operator == "/":
    print("Result", round(op.divide(a, b)))

else:
    print("Invalid Operator!")



