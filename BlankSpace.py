n=int(input())
for i in range (1,n+1):
    m=int(input())
    li=list(map(int,input().split()))
    count=0
    li1=[]
    for i in range (0,m):
        if li[i]==0:
            count+=1
        else:
            li1.append(count)
            count=0
    li1.append(count)
    print(max(li1))