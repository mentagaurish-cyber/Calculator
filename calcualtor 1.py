operation = input("provide operation")
num1 = int(input("enter number 1:"))
num2 = int(input("enter number 2:"))

if operation =="+":
    print(add(num1,num2))
elif operation == "-":
    print(sub(num1,num2))
elif operation == "*":
    print(mul(num1,num2))
elif operation == "/":
    print(div(num1,num2))
else:
    print("invalid operation")


    