l=[4,5,3,2,6,7,9,8]
print(l)
count=0
for i in l:
    count=count+i
print(count)
avg=count/len(l)
print(avg)
l.sort()
print("The smallest value is",l[0])
print("The largest value is",l[-1])