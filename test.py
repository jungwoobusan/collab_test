def sum(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def pow(a,b):
    return a**b
def mod(a,b):
    return a%b

num1 = int(input("enter a number"))
cul = input("enter your choice")
num2 = int(input("enter another number"))

if cul == "+":
    print(sum(num1,num2))
elif cul == "-":
    print(sub(num1,num2))
elif cul == "*":
    print(mul(num1,num2))
elif cul == "/":
    if num2 == 0:
        print("division by zero")
    else:
        print(div(num1,num2))
elif cul == "^":
    print(pow(num1,num2))
else:
    print(mod(num1,num2))
