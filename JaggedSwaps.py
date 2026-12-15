# n=int(input())
# for i in range (1,n+1):
#     m=int(input())
#     li=list(map(int,input().split()))
#     if (li==sorted(li)):
#         print("YES")
#     else:
#         for z in range (1,1000):
#             for j in range (1,m-1):
#                 if (li[j-1]<li[j] and li[j]>li[j+1]):
#                     t=li[j]
#                     li[j]=li[j+1]
#                     li[j+1]=t
#         # print(li)
#         # print(sorted(li))
#         if (li==sorted(li)):
#             print("YES")
#         else:
#             print("NO")