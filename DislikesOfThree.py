n=int(input())
for i in range (1,n+1):
    a=int(input())
    count=0
    ans=1
    j=0
    while (j<a):
        s=str(ans)
        if (s[len(s)-1]!='3' and ans%3!=0):
            j+=1
            ans+=1
        else:
            ans+=1
    print(ans-1)