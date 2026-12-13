print("=== SAYANTAN'S SMART CALCULATOR ===")

X = int(input("Enter Your First Number: "))
Y = int(input("Enter Your Second Number: "))
op = input("Enter Operator (+, -, *, /, **, //, %): ")

if op == '+':
    print("Result:", X + Y)
elif op == '-':
    print("Result:", X - Y)
elif op == '*':
    print("Result:", X * Y)
elif op == '/':
    if Y == 0:
        print("Error")
    else:
        print("Result:", X / Y)
elif op == '**':
    print("Result:", X ** Y)
elif op == '//':
    print("Result:", X // Y)
elif op == '%':
    print("Result:", X % Y)
else:
    print("ERROR: Wrong Operator !")

print("THANK YOU FOR USING SAYANTAN'S SMART CALCULATOR")
