# simple calculator
# using if else statement
# taking input from user

a=float(input("enter the 1st no: "))
b=float(input("enter the 2nd no: "))
op=input("enter the operator(+(add), -(subtraction), *(multiply), /(division), %(remainder), **(power): ")
if op=='+':
    print(a+b)
elif op=='-':
    print(a-b)
elif op=='*':
    print(a*b)
elif op=='/':
    print(a/b)
elif op=='%':
    print(a%b)
elif op=='**':
    print(a**b)
else:
    print("invalid operator")