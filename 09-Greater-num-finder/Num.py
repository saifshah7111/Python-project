a = int(input("Enter first num: "))
b = int(input("Enter second num: "))
c = int(input("Enter third num: "))

if a > b and a > c:
    print("The Greater Number is: ",a)
elif b > a and b > c:
    print("The Greater Number is: ",b)
else:
    print("The Greater Number is: ",c)        
