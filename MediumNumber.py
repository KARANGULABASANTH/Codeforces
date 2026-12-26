n=int(input())
for i in range (1,n+1):
    li=list(map(int,input().split()))
    for num in li:
        if num!=min(li) and num!=max(li):
            print(num)