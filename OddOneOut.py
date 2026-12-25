n=int(input())
for i in range (1,n+1):
    li=list(map(int,input().split()))
    di={}
    for num in li:
        if num in di:
            di[num]+=1
        else:
            di[num]=1
    for (key,value) in di.items():
        if value==1:
            print(key)