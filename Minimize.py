n=int(input())
for i in range (1,n+1):
    li=list(map(int,input().split()))
    c=(li[0]+li[1])//2
    print((c-li[0])+(li[1]-c))