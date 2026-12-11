n=int(input())
for i in range (1,n+1):
    li=[]
    m=int(input())
    li1=list(map(int,input().split()))
    for num in li1:
        if ((num-1)%3==0 or num%3==0):
            li.append(num)
    if (len(li)==0):
        print(-1)
    else:
        m1=min(li)
        print(m1)