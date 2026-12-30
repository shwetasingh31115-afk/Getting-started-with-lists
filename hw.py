a=int(input("Enter the starting value:"))
b=int(input("Enter the ending value:"))
odd=[]
even=[]
for n in range(a,b+1):
    square=n*n
    if square%2==0:
        even.append(square)
    else:
        odd.append(square)
print("Even:",even)
print("Odd:",odd)