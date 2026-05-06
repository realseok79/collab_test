def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a, b):
    return a*b



cul = input("Enter your choice: ")
if cul in "+,-,*,/":
    num1 = int(int(input("Enter a number: ")))
    num2 = int(input("Enter another number: "))
else:
    str1 = input("Enter a string: ")


if cul == "+":
    print(add(num1,num2))
elif cul == "-":
    print(sub(num1,num2))
elif cul == "*":
    print(mul(num1,num2))
elif cul == "/":
    if num2 != 0:
        print(div(num1,num2))
    else:
        print("Error, Zero division")
elif cul == "rev":
    print(reverse(str1))
else:
    print(is_even(n))