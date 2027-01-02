n=int(input())
for i in range (1,n+1):
    li=list(map(int,input().split()))
    if (li[0]<li[1] and li[1]<li[2]):
        print("STAIR")
    elif (li[0]<li[1] and li[1]>li[2]):
        print( "PEAK")
    else:
        print("NONE")