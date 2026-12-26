n=int(input())
for i in range (1,n+1):
    m=int(input())
    li=list(map(int,input().split()))
    l=len(li)
    p1=li[0:l//2]
    p2=li[l//2:l]
    s=sum(p1)
    s1=sum(p2)
    if (s%2==0 and s1%2==0):
        print("Yes")
    elif (s%2!=0 and s1%2!=0):
        print("Yes")
    else:
        print("No")