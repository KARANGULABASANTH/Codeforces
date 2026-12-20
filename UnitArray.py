# n=int(input())
# for i in range(1,n+1):
#     m=int(input())
#     li=list(map(int,input().split()))
#     di={-1:0,1:0}
#     for num in li:
#         di[num]+=1
#     count=0
#     while (di[1]<di[-1] or di[-1]%2!=0):
#         count+=1
#         di[1]+=1
#         di[-1]-=1
#     print(count)