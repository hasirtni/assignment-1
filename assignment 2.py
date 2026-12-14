x=int(input("enter 1st number:"))
y=int(input("enter 2nd number:"))
op=input("enter opterator: ")
if op=='+':
    print(x+y)
elif op=='-':
    print(x-y)
elif op=='*':
    print(x*y)
elif op=='/':
    print(x/y)
else:
    print("invalid operator")

