n=int(input())
for i in range (1,n+1):
    li=list(map(int,input().split()))
    m=input()
    s=input()
    count=0
    if s in m:
        print(0)
    elif (m==s):
        print(0)
    else:
        for i in range (1,10):
            if s not in m:
                m+=m
                count+=1
        if (count==0):
            print(-1)
        else:
            if s in m:
                print(count)
            else:
                print(-1)