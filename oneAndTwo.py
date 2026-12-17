import math 
n=int(input())
for i in range (1,n+1):
    m=int(input())
    li=list(map(int,input().split()))
    count=0
    s=set(li)
    for j in range (0,m-1):
            li1=li[0:j+1]
            li2=li[j+1:m]
            if (math.prod(li1)==math.prod(li2)):
                print(j+1)
                count+=1
                break
    if (count==0):
            print(-1)