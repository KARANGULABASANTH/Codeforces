n=int(input())
for i in range (1,n+1):
    m=int(input())
    li=list(map(int,input().split()))
    ans=0
    i=0
    pos=0
    count=0
    while (count<len(li)):
        count=0
        j=li.index(max(li))
        ans+=abs(pos-j)
        pos=j
        li[j]=0
        for num in li:
            if num==0:
                count+=1
    print(ans)