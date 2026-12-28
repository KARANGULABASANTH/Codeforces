n=int(input())
li=list(map(int,input().split()))
li1=[]
for num in li:
    if num<0:
        li1.append(-1*num)
    else:
        li1.append(num)
m=min(li1)
print(m)