# n=int(input())
# for i in range (1,n+1):
#     li=list(map(int,input().split()))
#     a=li[0]
#     d=li[1]
#     l=li[2]
#     r=li[3]
#     k=li[4]
#     for i in range (1,k+1):
#         if (i==1):
#             ans=a
#             if ans in range (l,r+1):
#                 ans=r+1
#         else:
#             ans+=d
#             if ans in range (l,r+1):
#                 ans=r+1
#     print(ans)